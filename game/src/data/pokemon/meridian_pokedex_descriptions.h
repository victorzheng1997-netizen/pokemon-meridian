#ifndef GUARD_MERIDIAN_POKEDEX_DESCRIPTIONS_H
#define GUARD_MERIDIAN_POKEDEX_DESCRIPTIONS_H

static const u8 *GetMeridianPokedexDescription(enum Species species)
{
    switch (species)
    {
    case SPECIES_ROCKRUFF:
        if (gSaveBlock2Ptr->playerGender == MALE)
            return COMPOUND_STRING(
                "At the cave mouth, Rockruff\n"
                "tests loose stones with a paw.\n"
                "MARIN lets it pick the way.");
        return COMPOUND_STRING(
            "At the cave mouth, Rockruff\n"
            "tests loose stones with a paw.\n"
            "ROWAN lets it pick the way.");
    case SPECIES_WINGULL:
        return COMPOUND_STRING(
            "SEABELL dockhands watch Wingull\n"
            "ride the wind over the quay\n"
            "without a beat of their wings.");
    case SPECIES_ZIGZAGOON:
        return COMPOUND_STRING(
            "Zigzagoon noses along the trail,\n"
            "turning at each new scent.\n"
            "Few fallen berries escape it.");
    case SPECIES_WOOPER:
        return COMPOUND_STRING(
            "After rain, Wooper leaves tiny\n"
            "tracks along the pond bank.\n"
            "By noon the mud dries smooth.");
    case SPECIES_MARILL:
        return COMPOUND_STRING(
            "Marill listens at the water's edge\n"
            "before slipping into the shallows.\n"
            "Its round tail bobs behind it.");
    case SPECIES_TYMPOLE:
        return COMPOUND_STRING(
            "Tympole gather under the bridge.\n"
            "A ripple from one can send the\n"
            "whole group darting for cover.");
    case SPECIES_SHROOMISH:
        return COMPOUND_STRING(
            "Shroomish settles under plants\n"
            "where fallen leaves hold water.\n"
            "Watch your step in the shade.");
    case SPECIES_SHELLOS:
        return COMPOUND_STRING(
            "Shellos inches over damp stone,\n"
            "folding its soft body to squeeze\n"
            "through gaps at the waterline.");
    case SPECIES_MUDBRAY:
        return COMPOUND_STRING(
            "CINDER QUAY crews brush clay\n"
            "from Mudbray's hooves after a haul.\n"
            "It won't budge till they've finished.");
    case SPECIES_ROLYCOLY:
        return COMPOUND_STRING(
            "Rolycoly rolls over rough ground,\n"
            "scattering grit in its wake.\n"
            "Its red eye peers through dust.");
    case SPECIES_TORKOAL:
        return COMPOUND_STRING(
            "The kiln crews spot Torkoal\n"
            "by the trail of smoke it leaves\n"
            "when it crosses the brick yard.");
    case SPECIES_ROOKIDEE:
        return COMPOUND_STRING(
            "Rookidee watches the trail from\n"
            "high posts. It rarely gives up\n"
            "a good perch to a rival.");
    case SPECIES_SWINUB:
        return COMPOUND_STRING(
            "Swinub roots for food beneath\n"
            "the snow. On CLOUDSTEP PATH,\n"
            "its trail looks like a furrow.");
    case SPECIES_SPHEAL:
        return COMPOUND_STRING(
            "Spheal rolls across the ice in\n"
            "lively groups. When one stops,\n"
            "the others tend to bump into it.");
    case SPECIES_GLIGAR:
        return COMPOUND_STRING(
            "Gligar holds fast to the cliff\n"
            "above FOGHORN WALK. It lets go\n"
            "when the wind can carry it.");
    case SPECIES_PINECO:
        return COMPOUND_STRING(
            "Pineco cling to low branches\n"
            "in SEDGE FLATS. From the path,\n"
            "they look just like cones.");
    case SPECIES_GIBLE:
        return COMPOUND_STRING(
            "Gible hides deep inside the\n"
            "PASS TUNNEL. The rock there\n"
            "is warmer than the open trail.");
    default:
        return NULL;
    }
}

#endif // GUARD_MERIDIAN_POKEDEX_DESCRIPTIONS_H
