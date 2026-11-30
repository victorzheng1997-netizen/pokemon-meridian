#ifndef GUARD_MERIDIAN_POSTGAME_H
#define GUARD_MERIDIAN_POSTGAME_H

bool32 MeridianHasPostgameMapGate(u8 mapGroup, u8 mapNum);
bool32 MeridianCanEnterPostgameMap(u8 mapGroup, u8 mapNum);
bool32 MeridianIsRegiChamber(u8 mapGroup, u8 mapNum);
struct Coords16 MeridianRegiContinuePosition(u8 mapNum, struct Coords16 position);
struct Coords16 MeridianFarwaterContinuePosition(u8 mapNum, struct Coords16 position);
bool32 MeridianTryStartRigLead(s16 x, s16 y);

#endif
