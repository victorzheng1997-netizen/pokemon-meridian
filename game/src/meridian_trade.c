#include "global.h"
#include "event_data.h"
#include "mail.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "overworld.h"
#include "random.h"
#include "constants/battle.h"
#include "constants/flags.h"
#include "constants/game_stat.h"
#include "constants/species.h"

bool32 MeridianTradeChartard(void)
{
    static const u8 sNickname[POKEMON_NAME_LENGTH + 1] = _("Chartard");
    const bool32 shiny = TRUE;
    u16 slot = gSpecialVar_0x8004;

    if (FlagGet(FLAG_MERIDIAN_TRADED_CHARTARD)
     || slot >= CalculatePlayerPartyCount()
     || CountPartyNonEggMons() < 2)
        return FALSE;

    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][slot];
    if (GetMonData(mon, MON_DATA_IS_EGG) || GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE)
        return FALSE;

    u8 level = max(5, GetMonData(mon, MON_DATA_LEVEL));
    u16 oldMail = GetMonData(mon, MON_DATA_MAIL);
    if (oldMail != MAIL_NONE)
        ClearMail(&gSaveBlock1Ptr->mail[oldMail]);

    // A local trade, but Chartard uses the recipient's own trainer identity.
    u32 personality = Random32();
    CreateMonWithIVs(mon, SPECIES_CHARMANDER, level, personality, OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
    SetMonData(mon, MON_DATA_IS_SHINY, &shiny);
    SetMonData(mon, MON_DATA_NICKNAME, sNickname);
    GiveMonInitialMoveset(mon);

    enum NationalDexOrder dexNum = SpeciesToNationalPokedexNum(SPECIES_CHARMANDER);
    GetSetPokedexFlag(dexNum, FLAG_SET_SEEN);
    HandleSetPokedexFlag(dexNum, FLAG_SET_CAUGHT, personality);
    FlagSet(FLAG_MERIDIAN_TRADED_CHARTARD);
    IncrementGameStat(GAME_STAT_POKEMON_TRADES);
    return TRUE;
}
