"""Shared paths and checked-in QA helpers."""
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import sys

QA = Path(__file__).resolve().parents[1]
ROOT = QA.parents[1]
LOCAL_QA = ROOT / ".local/qa"
DEFAULT_RUNNER = LOCAL_QA / "mgba-capture"
ENGINE = ROOT / ".local/engine"
sys.path.insert(0, str(QA))
# The existing QA entry point also exposes the save reader and native Save driver.
SAVE = run_path(str(QA / "save-carryover.py"))
Build, Format, Game = (SAVE[name] for name in ("Build", "Format", "Game"))
emulator = SAVE["CAPTURE"]["emulator"]
require = SAVE["require"]


def digest(path):
    with path.open("rb") as stream:
        return sha256(stream.read()).hexdigest()


def output_dir(path):
    path = path.resolve()
    require(path.is_relative_to(LOCAL_QA.resolve()) and path != LOCAL_QA.resolve(),
            "Choose an output directory under .local/qa/")
    path.mkdir(parents=True)
    return path


def add_build_arguments(parser, *, prefix=""):
    parser.add_argument(f"--{prefix}rom", type=Path, required=True)
    parser.add_argument(f"--{prefix}elf", type=Path, help="Defaults to the ROM path with an .elf suffix")
    parser.add_argument(f"--{prefix}engine", type=Path, default=ENGINE,
                        help="Engine source and headers for the build")


def load_pair(rom, elf, engine):
    build = Build(elf or rom.with_suffix(".elf"), engine)
    with rom.open("rb") as stream:
        require(stream.read(len(build.image)) == build.image, f"{rom} does not match {build.elf}")
    print(f"{digest(rom)} ROM {rom}\n{digest(build.elf)} ELF {build.elf}", flush=True)
    return build
