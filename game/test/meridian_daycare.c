#include "global.h"
#include "config_changes.h"
#include "daycare.h"
#include "event_data.h"
#include "pokemon.h"
#include "test/overworld_script.h"
#include "test/test.h"

static void DepositBothParents(void)
{
    struct DayCare *daycare = &gSaveBlock1Ptr->daycare;
    StorePokemonInDaycare(&gParties[B_TRAINER_PLAYER][0], &daycare->mons[0]);
    StorePokemonInDaycare(&gParties[B_TRAINER_PLAYER][0], &daycare->mons[1]);
}

TEST("Meridian Day Care regular Abilities use the other slot on a failed inheritance roll")
{
    u32 parentAbility;
    bool32 inherits;
    PARAMETRIZE { parentAbility = 0; inherits = TRUE; }
    PARAMETRIZE { parentAbility = 0; inherits = FALSE; }
    PARAMETRIZE { parentAbility = 1; inherits = TRUE; }
    PARAMETRIZE { parentAbility = 1; inherits = FALSE; }

    struct Pokemon egg;
    CreateMonWithIVs(&egg, SPECIES_ABRA, 1, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&egg, MON_DATA_ABILITY_NUM, &parentAbility);
    SetConfig(CONFIG_ABILITY_INHERITANCE, GEN_9);
    SET_RNG(RNG_DAYCARE_ABILITY_INHERITANCE, inherits);

    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    ZeroPlayerPartyMons();
    gSpecialVar_0x8000 = parentAbility;
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_ABRA, 10, gender=MON_FEMALE, abilityNum=VAR_0x8000;
        givemon SPECIES_ABRA, 10, gender=MON_MALE;
    );
    DepositBothParents();

    InheritAbility(&egg, &gSaveBlock1Ptr->daycare);
    EXPECT_EQ(GetMonData(&egg, MON_DATA_ABILITY_NUM), inherits ? parentAbility : parentAbility ^ 1);
}

TEST("Meridian Day Care generates both species from each split family after pickup")
{
    enum Species parent, expected;
    bool32 male;
    PARAMETRIZE { parent = SPECIES_NIDORAN_F; male = FALSE; expected = SPECIES_NIDORAN_F; }
    PARAMETRIZE { parent = SPECIES_NIDORAN_F; male = TRUE; expected = SPECIES_NIDORAN_M; }
    PARAMETRIZE { parent = SPECIES_NIDORAN_M; male = FALSE; expected = SPECIES_NIDORAN_F; }
    PARAMETRIZE { parent = SPECIES_NIDORAN_M; male = TRUE; expected = SPECIES_NIDORAN_M; }
    PARAMETRIZE { parent = SPECIES_ILLUMISE; male = FALSE; expected = SPECIES_ILLUMISE; }
    PARAMETRIZE { parent = SPECIES_ILLUMISE; male = TRUE; expected = SPECIES_VOLBEAT; }
    PARAMETRIZE { parent = SPECIES_VOLBEAT; male = FALSE; expected = SPECIES_ILLUMISE; }
    PARAMETRIZE { parent = SPECIES_VOLBEAT; male = TRUE; expected = SPECIES_VOLBEAT; }

    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    ZeroPlayerPartyMons();
    gSpecialVar_0x8000 = parent;
    RUN_OVERWORLD_SCRIPT(
        givemon VAR_0x8000, 10;
        givemon SPECIES_DITTO, 10;
    );
    DepositBothParents();
    ASSUME(GetDaycareCompatibilityScore(&gSaveBlock1Ptr->daycare) != PARENTS_INCOMPATIBLE);
    SET_RNG(RNG_DAYCARE_SPLIT_SPECIES, male);
    RUN_OVERWORLD_SCRIPT( special GiveEggFromDaycare; );

    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES), expected);
}

TEST("Meridian Day Care limits a father's Everstone form to the offspring's family")
{
    enum Species mother, expected;
    PARAMETRIZE { mother = SPECIES_VULPIX; expected = SPECIES_VULPIX_ALOLA; }
    PARAMETRIZE { mother = SPECIES_EEVEE; expected = SPECIES_EEVEE; }

    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    ZeroPlayerPartyMons();
    gSpecialVar_0x8000 = mother;
    RUN_OVERWORLD_SCRIPT(
        givemon VAR_0x8000, 10, gender=MON_FEMALE;
        givemon SPECIES_VULPIX_ALOLA, 10, item=ITEM_EVERSTONE, gender=MON_MALE;
    );
    DepositBothParents();
    ASSUME(GetDaycareCompatibilityScore(&gSaveBlock1Ptr->daycare) != PARENTS_INCOMPATIBLE);
    RUN_OVERWORLD_SCRIPT( special GiveEggFromDaycare; );

    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES), expected);
}
