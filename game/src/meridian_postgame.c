#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "meridian_postgame.h"
#include "script.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/vars.h"

extern const u8 MeridianFarwater_RigLead[];

static bool32 IsFirstSandbarVisit(s16 x, s16 y)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
        && x >= 8 && x <= 21 && y >= 52 && y <= 59
        && VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) == 4
        && FlagGet(FLAG_IS_CHAMPION);
}

bool32 MeridianPostgameResumeRigLead(void)
{
    s16 x, y;

    PlayerGetDestCoords(&x, &y);
    return IsFirstSandbarVisit(x - MAP_OFFSET, y - MAP_OFFSET);
}

bool32 MeridianTryStartRigLead(s16 x, s16 y)
{
    if (!IsFirstSandbarVisit(x, y))
        return FALSE;

    ScriptContext_SetupScript(MeridianFarwater_RigLead);
    return TRUE;
}

bool32 MeridianHasPostgameMapGate(u8 mapGroup, u8 mapNum)
{
    return mapGroup == MAP_GROUP(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
        && ((mapNum >= MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
             && mapNum <= MAP_NUM(MAP_MERIDIAN_SALVAGE_RIG))
            || mapNum == MAP_NUM(MAP_MERIDIAN_TRENCH_HOLLOW)
            || mapNum == MAP_NUM(MAP_MERIDIAN_QUARRY_DEEP));
}

bool32 MeridianCanEnterPostgameMap(u8 mapGroup, u8 mapNum)
{
    if (!MeridianHasPostgameMapGate(mapGroup, mapNum))
        return TRUE;
    if (!FlagGet(FLAG_IS_CHAMPION))
        return FALSE;

    switch (mapNum)
    {
    case MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 4;
    case MAP_NUM(MAP_MERIDIAN_REGIROCK_CHAMBER):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 2 && FlagGet(FLAG_MERIDIAN_VANE_BRIEFING_SEEN)
            && FlagGet(FLAG_MERIDIAN_DROWNED_GAUGE_REMNANT_CLEARED);
    case MAP_NUM(MAP_MERIDIAN_REGICE_CHAMBER):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 2 && FlagGet(FLAG_MERIDIAN_VANE_BRIEFING_SEEN)
            && FlagGet(FLAG_MERIDIAN_ICEHOUSE_REMNANT_CLEARED);
    case MAP_NUM(MAP_MERIDIAN_REGISTEEL_CHAMBER):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 2 && FlagGet(FLAG_MERIDIAN_VANE_BRIEFING_SEEN)
            && FlagGet(FLAG_MERIDIAN_WRACKYARD_REMNANT_CLEARED);
    case MAP_NUM(MAP_MERIDIAN_NEWMOON_ISLET):
        return FlagGet(FLAG_MERIDIAN_LUNAR_FEATHER_RECEIVED);
    case MAP_NUM(MAP_MERIDIAN_SALVAGE_RIG):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 5;
    case MAP_NUM(MAP_MERIDIAN_TRENCH_HOLLOW):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 6
            && FlagGet(FLAG_MERIDIAN_OLD_PAIR_UNLOCKED) && FlagGet(FLAG_MERIDIAN_TRENCH_HOLLOW_OPEN);
    case MAP_NUM(MAP_MERIDIAN_QUARRY_DEEP):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 6
            && FlagGet(FLAG_MERIDIAN_OLD_PAIR_UNLOCKED) && FlagGet(FLAG_MERIDIAN_QUARRY_DEEP_OPEN);
    default:
        return FALSE;
    }
}

bool32 MeridianIsRegiChamber(u8 mapGroup, u8 mapNum)
{
    return mapGroup == MAP_GROUP(MAP_MERIDIAN_REGIROCK_CHAMBER)
        && mapNum >= MAP_NUM(MAP_MERIDIAN_REGIROCK_CHAMBER)
        && mapNum <= MAP_NUM(MAP_MERIDIAN_REGISTEEL_CHAMBER);
}

void MeridianPostgameSetFarwaterGate(void)
{
    VarSet(VAR_TEMP_4, MeridianCanEnterPostgameMap(MAP_GROUP(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS),
                                                 MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)));
}

struct Coords16 MeridianFarwaterContinuePosition(u8 mapNum, struct Coords16 position)
{
    if (MeridianCanEnterPostgameMap(MAP_GROUP(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS),
                                   MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)))
        return position;

    // Put a save already on the trigger one Surf step back so stepping east still plays it.
    if ((mapNum == MAP_NUM(MAP_MERIDIAN_CROWN_LANDING) && position.x == 59 && position.y >= 41 && position.y <= 44)
     || (mapNum == MAP_NUM(MAP_MERIDIAN_GULLS_REST_HEIGHTS) && position.x == 55 && position.y == 47))
        position.x--;

    return position;
}

struct Coords16 MeridianRegiContinuePosition(u8 mapNum, struct Coords16 position)
{
    // Restart current chamber triggers that normally require stepping onto a tile.
    if (MeridianIsRegiChamber(MAP_GROUP(MAP_MERIDIAN_REGIROCK_CHAMBER), mapNum) && position.x == 8)
    {
        if (position.y == 29 || position.y == 11)
            position.y--;
        else if (position.y == 20)
            position.y++;
    }
    return position;
}
