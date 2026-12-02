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

AI_SINGLE_BATTLE_TEST("Meridian Trick and Thief round trips return one held item to its owner")
{
    bool32 thiefFirst;
    PARAMETRIZE { thiefFirst = FALSE; }
    PARAMETRIZE { thiefFirst = TRUE; }

    GIVEN {
        PLAYER(SPECIES_GARDEVOIR) { Level(100); Item(ITEM_LEFTOVERS); }
        PLAYER(SPECIES_AZUMARILL) { Level(100); Ability(ABILITY_HUGE_POWER); }
        OPPONENT(SPECIES_WOBBUFFET) {
            Level(5);
            Item(thiefFirst ? ITEM_NONE : ITEM_DAMP_ROCK);
            Moves(thiefFirst ? MOVE_THIEF : MOVE_SPLASH);
        }
    } WHEN {
        if (thiefFirst)
            TURN { MOVE(player, MOVE_SPLASH); }
        else
            TURN { MOVE(player, MOVE_TRICK); }
        TURN { SWITCH(player, 1); }
        if (thiefFirst)
        {
            // Keep the trainer from taking the item back after Trick.
            TURN { MOVE(player, MOVE_SUBSTITUTE); }
            TURN { MOVE(player, MOVE_TRICK); }
            TURN { MOVE(player, MOVE_PLAY_ROUGH, WITH_RNG(RNG_ACCURACY, TRUE)); }
        }
        else
        {
            TURN { MOVE(player, MOVE_THIEF); }
        }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(player->item, ITEM_LEFTOVERS);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), ITEM_LEFTOVERS);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_HELD_ITEM), ITEM_NONE);
        EXPECT(!CheckBagHasItem(ITEM_LEFTOVERS, 1));
        EXPECT(!CheckBagHasItem(ITEM_DAMP_ROCK, 1));
    }
}

AI_SINGLE_BATTLE_TEST("Meridian returns an intact player Berry traded to a trainer")
{
    bool32 consumed;
    PARAMETRIZE { consumed = FALSE; }
    PARAMETRIZE { consumed = TRUE; }

    GIVEN {
        PLAYER(SPECIES_DELPHOX) { Level(100); Ability(ABILITY_BLAZE); Item(ITEM_CHESTO_BERRY); }
        OPPONENT(SPECIES_PELIPPER) { Level(5); Item(ITEM_DAMP_ROCK); Moves(consumed ? MOVE_FLING : MOVE_SPLASH); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWITCHEROO); }
        TURN { MOVE(player, MOVE_PSYCHIC); }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(player->item, ITEM_DAMP_ROCK);
        EXPECT_EQ(opponent->item, consumed ? ITEM_NONE : ITEM_CHESTO_BERRY);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), consumed ? ITEM_NONE : ITEM_CHESTO_BERRY);
        EXPECT(!CheckBagHasItem(ITEM_DAMP_ROCK, 1));
    }
}

AI_SINGLE_BATTLE_TEST("Meridian returns a player's Recycled Berry from the trainer")
{
    GIVEN {
        PLAYER(SPECIES_DELPHOX) { Level(100); Attack(1); Ability(ABILITY_BLAZE); Item(ITEM_CHESTO_BERRY); }
        OPPONENT(SPECIES_PELIPPER) { Level(5); Moves(MOVE_SPLASH); }
    } WHEN {
        TURN { MOVE(player, MOVE_FLING); }
        TURN { MOVE(player, MOVE_RECYCLE); }
        TURN { MOVE(player, MOVE_TRICK); }
        TURN { MOVE(player, MOVE_PSYCHIC); }
    } THEN {
        EXPECT_EQ(gBattleOutcome, B_OUTCOME_WON);
        EXPECT_EQ(opponent->item, ITEM_CHESTO_BERRY);
        EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM), ITEM_CHESTO_BERRY);
    }
}
