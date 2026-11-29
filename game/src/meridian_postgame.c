#include "global.h"
#include "event_data.h"
#include "meridian_postgame.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/vars.h"

bool32 MeridianHasPostgameMapGate(u8 mapGroup, u8 mapNum)
{
    return mapGroup == MAP_GROUP(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
        && mapNum >= MAP_NUM(MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS)
        && mapNum <= MAP_NUM(MAP_MERIDIAN_SALVAGE_RIG);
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
    case MAP_NUM(MAP_MERIDIAN_NEWMOON_ISLET):
        return FlagGet(FLAG_MERIDIAN_LUNAR_FEATHER_RECEIVED);
    case MAP_NUM(MAP_MERIDIAN_SALVAGE_RIG):
        return VarGet(VAR_MERIDIAN_POSTGAME_CHAPTER) >= 5;
    default:
        // The three chamber headers reserve their map IDs for the next story slice.
        return FALSE;
    }
}
