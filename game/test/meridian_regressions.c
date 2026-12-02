#include "global.h"
#include "overworld.h"
#include "pokedex.h"
#include "region_map.h"
#include "test/test.h"

#if !IS_FRLG
TEST("Meridian Pokédex bitmap rejects invalid indices and retains valid boundaries")
{
    u32 operation;
    PARAMETRIZE { operation = FLAG_GET_SEEN; }
    PARAMETRIZE { operation = FLAG_GET_CAUGHT; }
    PARAMETRIZE { operation = FLAG_SET_SEEN; }
    PARAMETRIZE { operation = FLAG_SET_CAUGHT; }

    EXPECT_EQ(GetSetPokedexFlag(0, operation), 0);
    EXPECT_EQ(GetSetPokedexFlag(NATIONAL_DEX_COUNT + 1, operation), 0);
    EXPECT_EQ(GetSetPokedexFlag(0xFFFF, operation), 0);

    GetSetPokedexFlag(1, FLAG_SET_SEEN);
    GetSetPokedexFlag(NATIONAL_DEX_COUNT, FLAG_SET_CAUGHT);
    EXPECT(GetSetPokedexFlag(1, FLAG_GET_SEEN));
    EXPECT(GetSetPokedexFlag(NATIONAL_DEX_COUNT, FLAG_GET_CAUGHT));
}

TEST("Meridian Town Map places the Battle Factory cursor and player icon on Gull's Rest")
{
    const u16 factory = MAP_BATTLE_FRONTIER_BATTLE_FACTORY_LOBBY;
    const u16 harbor = MAP_MERIDIAN_GULLS_REST_HARBOR;
    gSaveBlock1Ptr->location.mapGroup = MAP_GROUP(factory);
    gSaveBlock1Ptr->location.mapNum = MAP_NUM(factory);
    gSaveBlock1Ptr->escapeWarp.mapGroup = MAP_GROUP(harbor);
    gSaveBlock1Ptr->escapeWarp.mapNum = MAP_NUM(harbor);
    gMapHeader = *Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(factory), MAP_NUM(factory));

    struct RegionMap map = {0};
    InitRegionMapData(&map, NULL, FALSE);
    map.initStep = 5; // Run the normal position step without loading VRAM.
    LoadRegionMapGfx();

    EXPECT_EQ(map.mapSecId, MAPSEC_MERIDIAN_GULLS_REST);
    EXPECT_EQ(map.cursorPosX, 7); // Town Map cursor coordinates are 1-based.
    EXPECT_EQ(map.cursorPosY, 11);
    EXPECT_EQ(map.playerIconSpritePosX, map.cursorPosX);
    EXPECT_EQ(map.playerIconSpritePosY, map.cursorPosY);
}
#endif
