#include "global.h"
#include "battle_setup.h"
#include "event_data.h"
#include "test/test.h"

#if !IS_FRLG
TEST("Meridian extended trainer flags preserve original progression flags")
{
    u16 first = LEGACY_TRAINER_FLAGS_COUNT_EMERALD;
    u16 last = MERIDIAN_TRAINER_BANK_2_FIRST_ID - 1;

    EXPECT_EQ(GetTrainerDefeatFlag(TRAINER_MERIDIAN_TERN), 0x857);
    EXPECT_EQ(GetTrainerDefeatFlag(TRAINER_MERIDIAN_MICA), 0x85F);
    EXPECT_EQ(GetTrainerDefeatFlag(TRAINER_MERIDIAN_PETRA), 0x8FA);
    EXPECT_EQ(GetTrainerDefeatFlag(first), 0x8E5);
    EXPECT_EQ(GetTrainerDefeatFlag(last), 0x91F);
    EXPECT_EQ(GetTrainerDefeatFlag(MERIDIAN_TRAINER_BANK_2_FIRST_ID), 0x493);
    EXPECT_EQ(GetTrainerDefeatFlag(TRAINER_MERIDIAN_DOUBLE_HUSH_CHAMPION), 0x406);
    EXPECT_EQ(FLAG_SYS_POKEMON_GET, 0x860);
    EXPECT_EQ(FLAG_BADGE01_GET, 0x867);

    FlagClear(FLAG_SYS_POKEMON_GET);
    FlagSet(FLAG_BADGE01_GET);
    SetTrainerFlag(TRAINER_MERIDIAN_MICA);
    SetTrainerFlag(first);
    SetTrainerFlag(last);
    EXPECT(HasTrainerBeenFought(first));
    EXPECT(HasTrainerBeenFought(last));
    EXPECT(!FlagGet(FLAG_SYS_POKEMON_GET));

    ClearTrainerFlag(first);
    EXPECT(!HasTrainerBeenFought(first));
    EXPECT(HasTrainerBeenFought(last));
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_MICA));
    EXPECT(FlagGet(FLAG_BADGE01_GET));

    ClearTrainerFlag(last);
    ClearTrainerFlag(TRAINER_MERIDIAN_MICA);
    FlagClear(FLAG_BADGE01_GET);
}
#endif
