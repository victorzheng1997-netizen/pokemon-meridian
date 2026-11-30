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
} sGaugeReadings[] =
{
    {MERIDIAN_SURVEY_GAUGE_SEABELL,    COMPOUND_STRING("Seabell: "),    COMPOUND_STRING("Steady tide")},
    {MERIDIAN_SURVEY_GAUGE_WEST,       COMPOUND_STRING("West bridge: "), COMPOUND_STRING("Slow swell")},
    {MERIDIAN_SURVEY_GAUGE_EAST,       COMPOUND_STRING("East bridge: "), COMPOUND_STRING("Turning tide")},
    {MERIDIAN_SURVEY_GAUGE_SEDGE,      COMPOUND_STRING("Sedge Flats: "), COMPOUND_STRING("Clear water")},
    {MERIDIAN_SURVEY_GAUGE_KILN,       COMPOUND_STRING("Kiln Road: "),   COMPOUND_STRING("Heat shimmer")},
    {MERIDIAN_SURVEY_GAUGE_FOGHORN,    COMPOUND_STRING("Foghorn Walk: "), COMPOUND_STRING("Lightning")},
    {MERIDIAN_SURVEY_GAUGE_COPPERLINE, COMPOUND_STRING("Copperline: "), COMPOUND_STRING("Static storm")},
    {MERIDIAN_SURVEY_GAUGE_COLDRUN,    COMPOUND_STRING("Coldrun Pass: "), COMPOUND_STRING("Sudden frost")},
};

void MeridianSurveyRecordGauge(void)
{
    VarSet(VAR_MERIDIAN_POSTGAME_GAUGES, VarGet(VAR_MERIDIAN_POSTGAME_GAUGES) | gSpecialVar_0x8004);
}

void MeridianSurveyFormatLog(void)
{
    static const u8 sUnread[] = _("Unread");
    u16 readings = VarGet(VAR_MERIDIAN_POSTGAME_GAUGES);
    u8 *line = gStringVar1;

    for (u32 i = 0; i < ARRAY_COUNT(sGaugeReadings); i++)
    {
        if (i != 0)
            *line++ = i % 2 == 0 ? CHAR_PROMPT_CLEAR : CHAR_NEWLINE;
        line = StringCopy(line, sGaugeReadings[i].site);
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

void MeridianSurveyBeginEncounter(void)
{
    u16 encounter = gSpecialVar_0x8004;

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
