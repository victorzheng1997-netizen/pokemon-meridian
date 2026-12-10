#include "global.h"
#include "battle.h"
#include "daycare.h"
#include "event_data.h"
#include "meridian_postgame.h"
#include "overworld.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/battle.h"
#include "constants/characters.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/meridian_survey.h"
#include "constants/moves.h"
#include "constants/pokemon.h"
#include "constants/species.h"
#include "constants/vars.h"

static const u16 sEncounterGauges[] =
{
    [MERIDIAN_SURVEY_ARTICUNO] = MERIDIAN_SURVEY_GAUGE_COLDRUN,
    [MERIDIAN_SURVEY_ZAPDOS]   = MERIDIAN_SURVEY_GAUGE_COPPERLINE,
    [MERIDIAN_SURVEY_MOLTRES]  = MERIDIAN_SURVEY_GAUGE_KILN,
    [MERIDIAN_SURVEY_RAIKOU]   = MERIDIAN_SURVEY_GAUGE_FOGHORN,
    [MERIDIAN_SURVEY_ENTEI]    = MERIDIAN_SURVEY_GAUGE_KILN,
    [MERIDIAN_SURVEY_SUICUNE]  = MERIDIAN_SURVEY_GAUGE_SEDGE,
};

static const struct
{
    u16 gauge;
    const u8 *site;
    const u8 *reading;
    u16 caughtFlag;
} sGaugeReadings[] =
{
    {MERIDIAN_SURVEY_GAUGE_SEABELL,     COMPOUND_STRING("Seabell: "),         COMPOUND_STRING("Steady tide"), 0},
    {MERIDIAN_SURVEY_GAUGE_WEST,        COMPOUND_STRING("West bridge: "),    COMPOUND_STRING("Slow swell"), 0},
    {MERIDIAN_SURVEY_GAUGE_EAST,        COMPOUND_STRING("East bridge: "),    COMPOUND_STRING("Turning tide"), 0},
    {MERIDIAN_SURVEY_GAUGE_SEDGE,       COMPOUND_STRING("Sedge Flats: "),     COMPOUND_STRING("Clear water"), 0},
    {MERIDIAN_SURVEY_GAUGE_KILN,        COMPOUND_STRING("Kiln Road: "),       COMPOUND_STRING("Heat shimmer"), 0},
    {MERIDIAN_SURVEY_GAUGE_FOGHORN,     COMPOUND_STRING("Foghorn Walk: "),    COMPOUND_STRING("Lightning"), 0},
    {MERIDIAN_SURVEY_GAUGE_COPPERLINE,  COMPOUND_STRING("Copperline: "),     COMPOUND_STRING("Static storm"), 0},
    {MERIDIAN_SURVEY_GAUGE_COLDRUN,     COMPOUND_STRING("Coldrun Pass: "),    COMPOUND_STRING("Sudden frost"), 0},
    {MERIDIAN_SURVEY_GAUGE_HUSH_TRENCH, COMPOUND_STRING("Hush Trench: "),     COMPOUND_STRING("Deep swell"), FLAG_MERIDIAN_KYOGRE_CAUGHT},
    {MERIDIAN_SURVEY_GAUGE_OLD_QUARRY,  COMPOUND_STRING("Old Quarry Road: "), COMPOUND_STRING("Ground heat"), FLAG_MERIDIAN_GROUDON_CAUGHT},
};

void MeridianSurveyRecordGauge(void)
{
    VarSet(VAR_MERIDIAN_POSTGAME_GAUGES, VarGet(VAR_MERIDIAN_POSTGAME_GAUGES) | gSpecialVar_0x8004);
}

void MeridianSurveyFormatLog(void)
{
    static const u8 sUnread[] = _("Unread");
    static const u8 sDone[] = _("Done");
    bool32 oldPairUnlocked = FlagGet(FLAG_MERIDIAN_OLD_PAIR_UNLOCKED);
    u16 readings = VarGet(VAR_MERIDIAN_POSTGAME_GAUGES);
    u8 *line = gStringVar1;

    for (u32 i = 0; i < ARRAY_COUNT(sGaugeReadings); i++)
    {
        if (sGaugeReadings[i].caughtFlag && !oldPairUnlocked)
            break;
        if (i != 0)
            *line++ = i % 2 == 0 ? CHAR_PROMPT_CLEAR : CHAR_NEWLINE;
        line = StringCopy(line, sGaugeReadings[i].site);
        if (sGaugeReadings[i].caughtFlag && FlagGet(sGaugeReadings[i].caughtFlag))
            line = StringCopy(line, sDone);
        else
            line = StringCopy(line, (readings & sGaugeReadings[i].gauge) ? sGaugeReadings[i].reading : sUnread);
    }
}

static bool32 IsEncounterUnlocked(u16 encounter)
{
    const u8 group = MAP_GROUP(MAP_MERIDIAN_REGIROCK_CHAMBER);
    switch (encounter)
    {
    case MERIDIAN_SURVEY_REGIROCK:
        return MeridianCanEnterPostgameMap(group, MAP_NUM(MAP_MERIDIAN_REGIROCK_CHAMBER));
    case MERIDIAN_SURVEY_REGICE:
        return MeridianCanEnterPostgameMap(group, MAP_NUM(MAP_MERIDIAN_REGICE_CHAMBER));
    case MERIDIAN_SURVEY_REGISTEEL:
        return MeridianCanEnterPostgameMap(group, MAP_NUM(MAP_MERIDIAN_REGISTEEL_CHAMBER));
    case MERIDIAN_SURVEY_CRESSELIA:
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 3 && FlagGet(FLAG_MERIDIAN_FULL_MOON_SURVEY_STARTED);
    case MERIDIAN_SURVEY_DARKRAI:
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 3
            && MeridianCanEnterPostgameMap(group, MAP_NUM(MAP_MERIDIAN_NEWMOON_ISLET));
    case MERIDIAN_SURVEY_LATIAS:
    case MERIDIAN_SURVEY_LATIOS:
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 4;
    default:
        return encounter < ARRAY_COUNT(sEncounterGauges)
            && (VarGet(VAR_MERIDIAN_POSTGAME_GAUGES) & sEncounterGauges[encounter])
            && (encounter != MERIDIAN_SURVEY_ENTEI || FlagGet(FLAG_MERIDIAN_MOLTRES_RESOLVED));
    }
}

bool32 MeridianSurveyEncounterReady(void)
{
    u16 encounter = gSpecialVar_0x8004;

    return FlagGet(FLAG_IS_CHAMPION)
        && VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 1
        && !((VarGet(VAR_MERIDIAN_POSTGAME_TRIED) | VarGet(VAR_MERIDIAN_POSTGAME_CAUGHT)) & encounter)
        && IsEncounterUnlocked(encounter);
}

static void SetSurveyWildMoves(u16 encounter)
{
    static const enum Move sCresseliaMoves[] = {
        MOVE_PSYCHIC, MOVE_MOONBLAST, MOVE_FUTURE_SIGHT, MOVE_LUNAR_BLESSING,
    };
    // Latias and Latios use their signature move, Dragon Pulse, Psychic, and Recover.
    // These sets omit self-KO and ally-only moves for the solo wild battles.
    static const enum Move sLatiasMoves[] = {
        MOVE_MIST_BALL, MOVE_DRAGON_PULSE, MOVE_PSYCHIC, MOVE_RECOVER,
    };
    static const enum Move sLatiosMoves[] = {
        MOVE_LUSTER_PURGE, MOVE_DRAGON_PULSE, MOVE_PSYCHIC, MOVE_RECOVER,
    };
    const enum Move *moves;

    switch (encounter)
    {
    case MERIDIAN_SURVEY_CRESSELIA:
        moves = sCresseliaMoves;
        break;
    case MERIDIAN_SURVEY_LATIAS:
        moves = sLatiasMoves;
        break;
    case MERIDIAN_SURVEY_LATIOS:
        moves = sLatiosMoves;
        break;
    default:
        return;
    }

    for (u32 slot = 0; slot < MAX_MON_MOVES; slot++)
        SetMonMoveSlot(&gParties[B_TRAINER_OPPONENT_A][0], moves[slot], slot);
}

void MeridianSurveyBeginEncounter(void)
{
    u16 encounter = gSpecialVar_0x8004;

    SetSurveyWildMoves(encounter);
    VarSet(VAR_TEMP_C, encounter);
    VarSet(VAR_MERIDIAN_POSTGAME_TRIED, VarGet(VAR_MERIDIAN_POSTGAME_TRIED) | encounter);

    // A whiteout leaves the map without running the battle's return script.
    if (encounter == MERIDIAN_SURVEY_MOLTRES)
        FlagSet(FLAG_MERIDIAN_MOLTRES_RESOLVED);
}

void MeridianSurveyFinishEncounter(void)
{
    if (gBattleOutcome == B_OUTCOME_CAUGHT)
        VarSet(VAR_MERIDIAN_POSTGAME_CAUGHT, VarGet(VAR_MERIDIAN_POSTGAME_CAUGHT) | VarGet(VAR_TEMP_C));
}

void MeridianSurveyRearmEncounters(void)
{
    VarSet(VAR_MERIDIAN_POSTGAME_TRIED, VarGet(VAR_MERIDIAN_POSTGAME_TRIED) & VarGet(VAR_MERIDIAN_POSTGAME_CAUGHT));
    if (!FlagGet(FLAG_MERIDIAN_RAYQUAZA_CAUGHT))
        FlagClear(FLAG_MERIDIAN_RAYQUAZA_TRIED);
}

void MeridianSurveyStageMoonlight(void)
{
    SetTimeOfDay(23);
}

void MeridianSurveyEndMoonlight(void)
{
    SetTimeOfDay(0);
}

bool32 MeridianSurveyEncounterSeen(void)
{
    return ((VarGet(VAR_MERIDIAN_POSTGAME_TRIED) | VarGet(VAR_MERIDIAN_POSTGAME_CAUGHT)) & gSpecialVar_0x8004) != 0;
}

void MeridianSurveyMarkWildFateful(void)
{
    const bool8 fateful = TRUE;
    SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_MODERN_FATEFUL_ENCOUNTER, &fateful);
}

bool32 MeridianSurveyGiveManaphyEgg(void)
{
    struct Pokemon egg;
    const bool8 fateful = TRUE;

    if (FlagGet(FLAG_MERIDIAN_MANAPHY_EGG_RECEIVED) || CalculatePlayerPartyCount() >= PARTY_SIZE)
        return FALSE;

    CreateEgg(&egg, SPECIES_MANAPHY, TRUE);
    SetMonData(&egg, MON_DATA_MODERN_FATEFUL_ENCOUNTER, &fateful);
    if (GiveCapturedMonToPlayer(&egg) != MON_GIVEN_TO_PARTY)
        return FALSE;

    FlagSet(FLAG_MERIDIAN_MANAPHY_EGG_RECEIVED);
    return TRUE;
}

bool32 MeridianSurveyCanChooseTagParty(void)
{
    u32 able = 0;
    const u32 partySize = CalculatePlayerPartyCount();

    for (u32 i = 0; i < partySize; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        if (!GetMonData(mon, MON_DATA_IS_EGG) && GetMonData(mon, MON_DATA_HP) != 0)
            able++;
    }

    return able >= 3;
}
