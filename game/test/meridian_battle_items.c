#include "global.h"
#include "item.h"
#include "test/battle.h"

AI_SINGLE_BATTLE_TEST("Meridian Switcheroo clears NPC held items and restores non-Berry player items")
{
    enum Item original;
    PARAMETRIZE { original = ITEM_NONE; }
    PARAMETRIZE { original = ITEM_LEFTOVERS; }

    GIVEN {
        PLAYER(SPECIES_DELPHOX) { Level(100); Ability(ABILITY_BLAZE); Item(original); }
        OPPONENT(SPECIES_PELIPPER) { Level(1); Item(ITEM_DAMP_ROCK); Moves(MOVE_SPLASH); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWITCHEROO); }
        TURN { MOVE(player, MOVE_PSYCHIC); }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(player->item, ITEM_DAMP_ROCK);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), original);
        EXPECT(!CheckBagHasItem(ITEM_DAMP_ROCK, 1));
    }
}

AI_DOUBLE_BATTLE_TEST("Meridian NPC held-item ownership follows Trick and Bestow across allies")
{
    bool32 bestow;
    PARAMETRIZE { bestow = FALSE; }
    PARAMETRIZE { bestow = TRUE; }

    GIVEN {
        PLAYER(SPECIES_GARDEVOIR) { Level(100); }
        PLAYER(SPECIES_DELPHOX) { Level(100); Ability(ABILITY_BLAZE); }
        OPPONENT(SPECIES_PELIPPER) { Level(1); Item(ITEM_DAMP_ROCK); Moves(MOVE_SPLASH); }
        OPPONENT(SPECIES_LOMBRE) { Level(1); Moves(MOVE_SPLASH); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_TRICK, target: opponentLeft); }
        TURN {
            if (bestow)
                MOVE(playerLeft, MOVE_BESTOW, target: playerRight);
            else
                MOVE(playerRight, MOVE_TRICK, target: playerLeft);
        }
        TURN {
            MOVE(playerLeft, MOVE_PSYCHIC, target: opponentLeft);
            MOVE(playerRight, MOVE_PSYCHIC, target: opponentRight);
        }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(playerRight->item, ITEM_DAMP_ROCK);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), ITEM_NONE);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_HELD_ITEM), ITEM_NONE);
        EXPECT(!CheckBagHasItem(ITEM_DAMP_ROCK, 1));
    }
}

AI_SINGLE_BATTLE_TEST("Meridian Recycle keeps a restored NPC Berry temporary")
{
    GIVEN {
        PLAYER(SPECIES_MUNCHLAX) { Level(100); Ability(ABILITY_THICK_FAT); }
        OPPONENT(SPECIES_WOBBUFFET) { Level(50); Item(ITEM_ORAN_BERRY); Moves(MOVE_SPLASH); }
    } WHEN {
        TURN { MOVE(player, MOVE_COVET); }
        TURN { MOVE(player, MOVE_FLING); }
        TURN { MOVE(player, MOVE_RECYCLE); }
        TURN { MOVE(player, MOVE_GIGA_IMPACT); }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(player->item, ITEM_ORAN_BERRY);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), ITEM_NONE);
        EXPECT(!CheckBagHasItem(ITEM_ORAN_BERRY, 1));
    }
}
