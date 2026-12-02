#include "global.h"
#include "battle_setup.h"
#include "daycare.h"
#include "event_data.h"
#include "item.h"
#include "overworld.h"
#include "pokedex.h"
#include "pokemon_storage_system.h"
#include "region_map.h"
#include "test/test.h"

#if !IS_FRLG
void MigrateMeridianCollidingFlags(void);
void RepairMeridianGiftReceipts(void);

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

TEST("Meridian legacy Pella flag remains a win only without Treecko receipt evidence")
{
    bool32 treecko;
    PARAMETRIZE { treecko = FALSE; }
    PARAMETRIZE { treecko = TRUE; }

    FlagClear(FLAG_MERIDIAN_FLAG_COLLISIONS_MIGRATED);
    FlagSet(FLAG_MERIDIAN_DROWNED_GAUGE_ENTRY);
    EXPECT_EQ(GetTrainerDefeatFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA), 0x4E1);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA);
    if (treecko)
        GetSetPokedexFlag(NATIONAL_DEX_TREECKO, FLAG_SET_CAUGHT);

    MigrateMeridianCollidingFlags();
    EXPECT_EQ(FlagGet(FLAG_MERIDIAN_GIFT_TREECKO), treecko);
    EXPECT_EQ(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA), !treecko);

    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA);
    MigrateMeridianCollidingFlags();
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA));
}

TEST("Meridian legacy gifts check Day Care origin and PC items")
{
    bool32 correctOrigin;
    PARAMETRIZE { correctOrigin = TRUE; }
    PARAMETRIZE { correctOrigin = FALSE; }

    struct Pokemon mon;
    u8 dittoOrigin = correctOrigin ? MAPSEC_MERIDIAN_CLAYTURN : MAPSEC_ROUTE_117;
    u8 mudkipOrigin = correctOrigin ? MAPSEC_MERIDIAN_REEDCROSS : MAPSEC_MERIDIAN_BREAKWATER;
    CreateMonWithIVs(&mon, SPECIES_DITTO, 15, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&mon, MON_DATA_MET_LOCATION, &dittoOrigin);
    StorePokemonInDaycare(&mon, &gSaveBlock1Ptr->daycare.mons[0]);
    CreateMonWithIVs(&mon, SPECIES_MARSHTOMP, 17, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&mon, MON_DATA_MET_LOCATION, &mudkipOrigin);
    StorePokemonInDaycare(&mon, &gSaveBlock1Ptr->daycare.mons[1]);

    FlagClear(FLAG_MERIDIAN_FLAG_COLLISIONS_MIGRATED);
    FlagClear(FLAG_MERIDIAN_GIFT_DITTO);
    FlagClear(FLAG_MERIDIAN_GIFT_MUDKIP);
    FlagClear(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE);
    SetBagItemsPointers();
    EXPECT(AddPCItem(ITEM_ICE_STONE, 1));
    EXPECT(!CheckBagHasItem(ITEM_ICE_STONE, 1));
    EXPECT(!GetSetPokedexFlag(NATIONAL_DEX_GLACEON, FLAG_GET_CAUGHT));

    MigrateMeridianCollidingFlags();
    EXPECT_EQ(FlagGet(FLAG_MERIDIAN_GIFT_DITTO), correctOrigin);
    EXPECT_EQ(FlagGet(FLAG_MERIDIAN_GIFT_MUDKIP), correctOrigin);
    EXPECT(FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE));
    EXPECT(CheckPCHasItem(ITEM_ICE_STONE, 1));
}

TEST("Meridian recovers a held Coldrun Ice Stone from party, PC or Day Care")
{
    u32 storage;
    PARAMETRIZE { storage = 0; }
    PARAMETRIZE { storage = 1; }
    PARAMETRIZE { storage = 2; }

    struct Pokemon mon;
    enum Item stone = ITEM_ICE_STONE;
    CreateMonWithIVs(&mon, SPECIES_EEVEE, 20, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&mon, MON_DATA_HELD_ITEM, &stone);
    if (storage == 0)
        gParties[B_TRAINER_PLAYER][0] = mon;
    else if (storage == 1)
        SetBoxMonAt(0, 0, &mon.box);
    else
        StorePokemonInDaycare(&mon, &gSaveBlock1Ptr->daycare.mons[0]);

    FlagClear(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE);
    FlagClear(FLAG_MERIDIAN_FLAG_COLLISIONS_MIGRATED);
    FlagClear(FLAG_MERIDIAN_GIFT_RECEIPTS_REPAIRED);
    FlagSet(FLAG_MERIDIAN_DROWNED_GAUGE_ENTRY);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN);
    EXPECT(!CheckBagHasItem(stone, 1));
    EXPECT(!CheckPCHasItem(stone, 1));

    MigrateMeridianCollidingFlags();
    EXPECT(FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE));
    EXPECT(!HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN));

    // A save already stamped by the original migration repairs the receipt
    // while preserving a legitimate defeat recorded in the meantime.
    FlagClear(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN);
    MigrateMeridianCollidingFlags();
    EXPECT(!FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE));
    RepairMeridianGiftReceipts();
    EXPECT(FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE));
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN));
}

TEST("Meridian repairs stamped gift receipts once and preserves trainer bits")
{
    bool32 correctOrigin;
    PARAMETRIZE { correctOrigin = FALSE; }
    PARAMETRIZE { correctOrigin = TRUE; }

    struct Pokemon mon;
    u8 dittoOrigin = correctOrigin ? MAPSEC_MERIDIAN_CLAYTURN : MAPSEC_ROUTE_117;
    u8 mudkipOrigin = correctOrigin ? MAPSEC_MERIDIAN_REEDCROSS : MAPSEC_MERIDIAN_BREAKWATER;
    CreateMonWithIVs(&mon, SPECIES_DITTO, 25, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&mon, MON_DATA_MET_LOCATION, &dittoOrigin);
    StorePokemonInDaycare(&mon, &gSaveBlock1Ptr->daycare.mons[0]);
    CreateMonWithIVs(&mon, SPECIES_MARSHTOMP, 30, Random32(), OTID_STRUCT_PLAYER_ID, 0);
    SetMonData(&mon, MON_DATA_MET_LOCATION, &mudkipOrigin);
    StorePokemonInDaycare(&mon, &gSaveBlock1Ptr->daycare.mons[1]);

    FlagSet(FLAG_MERIDIAN_FLAG_COLLISIONS_MIGRATED);
    FlagClear(FLAG_MERIDIAN_GIFT_RECEIPTS_REPAIRED);
    FlagClear(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE);
    FlagClear(FLAG_MERIDIAN_GIFT_DITTO);
    FlagClear(FLAG_MERIDIAN_GIFT_MUDKIP);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA);
    ClearTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_CARYS);
    SetTrainerFlag(TRAINER_MERIDIAN_DROWNED_GAUGE_IVEN);
    if (correctOrigin)
        EXPECT(AddPCItem(ITEM_ICE_STONE, 1));

    RepairMeridianGiftReceipts();
    EXPECT(FlagGet(FLAG_MERIDIAN_FLAG_COLLISIONS_MIGRATED));
    EXPECT(FlagGet(FLAG_MERIDIAN_GIFT_RECEIPTS_REPAIRED));
    EXPECT_EQ(FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE), correctOrigin);
    EXPECT_EQ(FlagGet(FLAG_MERIDIAN_GIFT_DITTO), correctOrigin);
    EXPECT_EQ(FlagGet(FLAG_MERIDIAN_GIFT_MUDKIP), correctOrigin);
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_TARN));
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_PELLA));
    EXPECT(!HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_CARYS));
    EXPECT(HasTrainerBeenFought(TRAINER_MERIDIAN_DROWNED_GAUGE_IVEN));

    if (!correctOrigin)
        EXPECT(AddPCItem(ITEM_ICE_STONE, 1));
    RepairMeridianGiftReceipts();
    EXPECT_EQ(FlagGet(FLAG_ITEM_MERIDIAN_COLDRUN_ICE_STONE), correctOrigin);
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
