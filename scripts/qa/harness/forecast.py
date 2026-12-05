"""Read-only battle forecasts. All actions still go through controller inputs."""
from dataclasses import dataclass
from struct import unpack_from
from statistics import mean

# ARM APCS layout from the pinned engine's headers (include/battle.h, move.h).
AI_SPEED = 46
AI_DAMAGE = 56
AI_EFFECTIVENESS = 568
AI_ACCURACY = 824
AI_LIMITATIONS = 888

ECHOED_VOICE = 497
SIDE_REFLECT = 1 << 0
SIDE_LIGHTSCREEN = 1 << 1
SIDE_AURORA_VEIL = 1 << 11
PHYSICAL = 1
SPECIAL = 2


@dataclass(frozen=True)
class Move:
    slot: int
    id: int
    priority: int
    accuracy: float
    low: int
    high: int
    expected: float
    effectiveness: float
    flinch: float

    def rolls(self):
        if not self.high:
            return [(0, 1.0)]
        # The native cache supplies the 85% and 100% endpoints. Interpolate
        # the intervening rolls for HP/KO projections.
        return [(0, 1 - self.accuracy)] + [
            (round(self.low + (self.high - self.low) * i / 15), self.accuracy / 16)
            for i in range(16)
        ]


def post_hit(hp, outcomes):
    return sum(max(0, hp - damage) * chance for damage, chance in outcomes)


def ko_chance(hp, outcomes):
    return sum(chance for damage, chance in outcomes if damage >= hp)


def first_chance(own, foe, speed, foe_speed):
    left, right = (own.priority, speed), (foe.priority, foe_speed)
    return 1.0 if left > right else 0.0 if left < right else 0.5


class Forecast:
    def __init__(self, ctx, g, user, target, trainer):
        self.ctx = ctx
        self.g = g
        self.user = user
        self.target = target
        self.trainer = trainer
        self.cache = g.read(g.u("gAiLogicData", 4), AI_LIMITATIONS + 4)
        self.speed, self.foe_speed = unpack_from("<HH", self.cache, AI_SPEED)
        if not self.speed or not self.foe_speed:
            self.speed, self.foe_speed = user["speed"], target["speed"]
        self.own_moves = self.moves(user, target, (0, 1))
        self.foe_moves = self.moves(target, user, (1, 0))
        self.last_move = g.u("gLastMoves", 4) >> 16
        self.is_random_wild = not trainer and not any(self.cache[AI_ACCURACY + 16:AI_ACCURACY + 20])
        self.attack = max(self.own_moves, key=self.attack_key, default=None)
        self.opponent = self.opponent_plan()
        self.incoming = self.incoming_to(user)

    def moves(self, user, target, sides=None):
        options = []
        for slot, (move, pp) in enumerate(zip(user["moves"], user["pp"])):
            if not move or not pp or (move == 252 and not user.get("first_turn", True)):
                continue
            record = self.ctx.move_record(move)
            effect, aux = unpack_from("<II", record)
            kind, category = (effect >> 16) & 31, (effect >> 21) & 3
            priority = record[12] & 15
            priority = priority - 16 if priority >= 8 else priority
            effectiveness = self.ctx.efficacy(kind, target["types"])
            if sides and self.cache[AI_LIMITATIONS + sides[0]] & (1 << slot):
                continue
            index = (sides[0] * 4 + sides[1]) * 4 + slot if sides else None
            hit = self.cache[AI_ACCURACY + index] if index is not None else 0
            if hit:
                low, mid, high = unpack_from("<HHH", self.cache, AI_DAMAGE + 8 * index)
                accuracy = min(100, hit) / 100
                effectiveness = unpack_from("<I", self.cache, AI_EFFECTIVENESS + 4 * index)[0] / 4096
            else:
                low, high, _ = self.ctx.move_damage(move, user, target)
                accuracy = self.ctx.move_accuracy(move, user, target, aux)
                mid = mean((low, high))
                # Sol's reserve forecast correction (orrin-followup): track active Echoed Voice
                # ramp and opponent Reflect / Light Screen / Aurora Veil on reserve estimates.
                factor = 1.0
                if user is self.target and move == ECHOED_VOICE and hasattr(self, "foe_moves"):
                    active_mv = next((m for m in self.foe_moves if m.id == ECHOED_VOICE), None)
                    _, base_high, _ = self.ctx.move_damage(move, user, self.user)
                    if active_mv and base_high:
                        factor *= active_mv.high / base_high
                if target is self.target and category in (PHYSICAL, SPECIAL):
                    screens = self.g.u(self.g.addr("gSideStatuses") + 4, 4)
                    if (screens & SIDE_AURORA_VEIL) or (category == PHYSICAL and (screens & SIDE_REFLECT)) or (category == SPECIAL and (screens & SIDE_LIGHTSCREEN)):
                        factor *= 0.5
                if factor != 1.0:
                    low = round(low * factor)
                    high = round(high * factor)
                    mid *= factor
            if category and user["status"] & 0x40:
                accuracy *= 0.75
            options.append(Move(slot, move, priority, accuracy, low, high, mid * accuracy,
                                effectiveness, self.ctx.flinch_chance(record)))
        return options

    def attack_key(self, move):
        predicted = self.likely_attack(move)
        ahead = first_chance(move, predicted, self.speed, self.foe_speed) if predicted else 1
        interruption = self.interrupt_chance(self.user["hp"], predicted)
        act = 1 - (1 - ahead) * interruption
        useful = sum(min(self.target["hp"], damage) * chance for damage, chance in move.rolls())
        return (act * useful, act * ko_chance(self.target["hp"], move.rolls()), move.expected)

    @staticmethod
    def interrupt_chance(hp, move):
        if move is None:
            return 0
        return sum(
            chance * (1 if damage >= hp else move.flinch if damage else 0)
            for damage, chance in move.rolls()
        )

    def likely_attack(self, own):
        def score(move):
            ahead = 1 - first_chance(own, move, self.speed, self.foe_speed) if own else 0
            ko = ko_chance(self.user["hp"], move.rolls())
            return (ko * ahead, ko, move.expected, move.id == self.last_move)
        return max(self.foe_moves, key=score, default=None)

    def opponent_plan(self):
        if not self.foe_moves:
            return []
        if self.is_random_wild:
            return [(move, 1 / len(self.foe_moves)) for move in self.foe_moves]
        likely = self.likely_attack(self.attack)
        if self.ctx.opponent_has_reserve and self.attack and self.attack.expected:
            if not likely.expected and self.attack.effectiveness > 1:
                return [(None, 1.0)]
        if not ko_chance(self.user["hp"], likely.rolls()):
            observed_setup = next((m for m in self.foe_moves if m.id == self.last_move and not m.high), None)
            if observed_setup and observed_setup.id in self.ctx.setup_moves:
                # Observed setup remains plausible while it can still raise
                # the relevant stat. Keep the damaging option in the forecast.
                return [(likely, 0.5), (observed_setup, 0.5)]
        return [(likely, 1.0)]

    def incoming_to(self, target, plan=None):
        forecast = []
        alternatives = {move.id: move for move in self.moves(self.target, target)}
        for move, probability in self.opponent if plan is None else plan:
            if move is None:
                forecast.append((0, probability))
                continue
            estimate = move if target is self.user else alternatives.get(move.id, move)
            forecast.extend((damage, chance * probability) for damage, chance in estimate.rolls())
        return forecast or [(0, 1.0)]

    def plan_against_reserve(self, member):
        # The current action follows the forecast against the outgoing
        # Pokémon. On later turns the opponent can target the new matchup.
        moves = self.moves(self.target, member)
        if self.is_random_wild and moves:
            return [(move, 1 / len(moves)) for move in moves]
        attack = max(moves, key=lambda move: (ko_chance(member["hp"], move.rolls()),
                                               move.expected, move.priority), default=None)
        return [(attack, 1.0)] if attack else []

    def trade(self, member, hp):
        """Project how much of the current foe this member can remove before fainting."""
        if hp <= 0:
            return (0.0, 0.0)
        active = member is self.user
        speed = self.speed if active else member["speed"]
        plan = self.opponent if active else self.plan_against_reserve(member)
        incoming = self.incoming if active else self.incoming_to(member, plan)
        hp_loss = sum(damage * chance for damage, chance in incoming)
        options = self.own_moves if active else self.moves(member, self.target)
        best = (0.0, 0.0)
        for move in options:
            if not move.expected:
                continue
            first = sum(
                chance * (first_chance(move, foe, speed, self.foe_speed) if foe else 1)
                for foe, chance in plan
            ) if plan else 1
            if active:
                interrupt = sum(chance * self.interrupt_chance(hp, foe) for foe, chance in plan)
            else:
                interrupt = ko_chance(hp, incoming)
            can_act = 1 - (1 - first) * interrupt
            if hp_loss:
                strikes = can_act + max(0, hp / hp_loss - (2 - first))
            else:
                strikes = self.target["hp"] / move.expected
            dealt = min(self.target["hp"], strikes * move.expected)
            left = max(0, hp - max(0, self.target["hp"] / move.expected - first) * hp_loss)
            best = max(best, (dealt / self.target["hp"], left / member["maximum"]))
        return best

    def healing(self, bag, items):
        """Eligibility uses the same opponent forecast with and without the item."""
        hp = self.user["hp"]
        without = post_hit(hp, self.incoming)
        current = self.trade(self.user, hp)
        options = []
        for item, amount in items:
            # A Full Restore at full HP is a status cure, not an HP heal.
            capped = min(self.user["maximum"], hp + amount)
            restored = post_hit(capped, self.incoming)
            if bag.get(item, 0) and restored > without:
                options.append((self.trade(self.user, restored), restored, amount, item, capped))
        # The bag controls availability. Rank eligible heals against the
        # forecast from attacking now. If an item buys no better exchange,
        # attacking avoids a turn that would just repeat the same position.
        best = max(options, key=lambda option: (option[0], option[1], -option[2]), default=None)
        return without, options, best if best and best[0][0] > current[0] else None

    def switch(self, members):
        current = self.trade(self.user, self.user["hp"])
        if current[0] >= 1:
            return None, []
        options = []
        for slot, member in members:
            incoming = self.incoming_to(member)
            after = post_hit(member["hp"], incoming)
            trade = self.trade(member, after)
            strongest = max(self.moves(member, self.target), key=lambda move: move.expected, default=None)
            takes_better = sum(d * c for d, c in incoming) < sum(d * c for d, c in self.incoming)
            if not (takes_better or (strongest and strongest.effectiveness > 1)) or trade <= current:
                continue
            # Compare party HP before spending a move to enter. A small
            # improvement against the foe is lost if the rest of the party
            # pays more for the switch than combat with the current lead.
            partner_fraction = member["hp"] / member["maximum"]
            user_fraction = self.user["hp"] / self.user["maximum"]
            party_value = trade[0] + trade[1] + user_fraction - partner_fraction
            if party_value > sum(current):
                options.append((trade, slot, after, party_value))
        return max(options, key=lambda option: option[3], default=None), options
