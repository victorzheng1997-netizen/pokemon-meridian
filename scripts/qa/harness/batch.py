"""Replay one native single-trainer battle with independent frame delays and turn-one parity."""
import argparse
import json
from pathlib import Path
from shutil import copyfile

from battle import BattleDriver, BattleGame
from common import add_build_arguments, digest, emulator, load_pair, output_dir, require
from native import DIRECTIONS, KEYS, load_format


def start_battle(game, trigger):
    if trigger == "a":
        game.tap("a", delay=60)
    else:
        game.run(14, KEYS[trigger])
        game.run(20)
    for _ in range(70):
        if game.battle():
            return
        game.tap("a", delay=50)
    raise ValueError(f"Battle did not start with {trigger}: {game.state()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_build_arguments(parser)
    parser.add_argument("--runner", type=Path, required=True, help="Compiled mgba-batch runner")
    parser.add_argument("--fixture", type=Path, required=True, help="Earned save at the battle approach tile")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-revision", help="Commit that produced the supplied ROM")
    parser.add_argument("--prep-note", action="append", default=[], help="Record fixture preparation or deviations")
    parser.add_argument("--trainer-id", type=int, required=True)
    parser.add_argument("--starter-slot", type=int, choices=range(1, 7), required=True,
                        help="One-based slot of the original starter or evolution")
    parser.add_argument("--face", choices=DIRECTIONS, help="Turn to face an adjacent opponent before recording")
    parser.add_argument("--trigger", choices=("a", *DIRECTIONS), default="a",
                        help="Talk or take a step to start the battle")
    parser.add_argument("--ace", help="Opponent ace's name, for preserving a type answer")
    parser.add_argument("--answer-type", type=int, choices=range(1, 21), action="append", default=[],
                        help="Repeat for the compiled type IDs that answer the ace")
    parser.add_argument("--trials", type=int, default=20)
    parser.add_argument("--first-delay", type=int, default=17)
    parser.add_argument("--delay-step", type=int, default=29)
    parser.add_argument("--allow-below-parity", action="store_true", help="Allow a diagnostic run")
    args = parser.parse_args()
    require(args.trials > 0 and args.first_delay >= 0 and args.delay_step > 0, "Invalid trial count or frame delays")
    require(bool(args.ace) == bool(args.answer_type), "Supply both --ace and --answer-type or neither")
    output = output_dir(args.out)
    build = load_pair(args.rom, args.elf, args.engine)
    fmt = load_format(build)
    driver = BattleDriver(build, fmt, args.ace, args.answer_type)
    digest_before = digest(args.fixture)
    save = output / "battle.sav"
    copyfile(args.fixture, save)
    counter, _, block1, block2 = fmt.flash(save.read_bytes())
    mode, expected = fmt.location(block1, block2)
    require(mode == "native", "A target battle requires a native field save")
    (output / "run.json").write_text(json.dumps({
        **vars(args), "fixture_sha256": digest_before, "rom_sha256": digest(args.rom),
        "elf_sha256": digest(build.elf), "position": expected,
    }, default=str, indent=2) + "\n")

    wins, seeds = 0, set()
    with emulator(args.runner, args.rom, save) as emu, (output / "trials.jsonl").open("w") as stream:
        game = BattleGame(emu, build, fmt, output)
        # Match the original target driver so a fixed RTC and delay list reproduce trials.
        game.run(200)
        for _ in range(55):
            if game.idle():
                break
            game.tap("a", delay=95)
        game.run(120)
        require(game.idle() and game.number("gSaveCounter", 4) == counter and game.where() == expected,
                f"Native Continue did not load the expected generation and position: {game.state()}")
        if args.face:
            game.run(8, KEYS[args.face])
            game.run(8)
            require(game.idle() and game.where() == expected, f"--face moved or interrupted the player: {game.state()}")

        emu.command("save")
        for index in range(args.trials):
            emu.command("load")
            delay = args.first_delay + args.delay_step * index
            game.run(delay)
            rng = game.read("gRngValue", 16).hex()
            require(rng not in seeds, f"Repeated RNG state after {delay} frames")
            seeds.add(rng)
            start_battle(game, args.trigger)
            result = driver.trial(game, trainer_id=args.trainer_id, starter_slot=args.starter_slot - 1,
                                  allow_below_parity=args.allow_below_parity)
            wins += result["won"]
            row = dict(result, attempt=index + 1, rng=rng, delay=delay, diagnostic=args.allow_below_parity)
            stream.write(json.dumps(row) + "\n")
            stream.flush()
            print(f"{index + 1}/{args.trials}: outcome {row['outcome']}, {row['turns']} turns, "
                  f"starter {row['starter_level']}/{row['party_max']}, Exp. Share {row['exp_share']}", flush=True)
    require(digest(args.fixture) == digest_before, "Source fixture changed during the batch")
    print(f"{wins}/{args.trials} wins, {len(seeds)} distinct RNG states", flush=True)


if __name__ == "__main__":
    main()
