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
    case SPECIES_CROAGUNK:
        return COMPOUND_STRING(
            "A croak in SEDGE FLATS\n"
            "often comes from beneath\n"
            "the plank you just crossed.");
    case SPECIES_TOXICROAK:
        return COMPOUND_STRING(
            "It stands watch at the reeds.\n"
            "Its throat swells at the sound\n"
            "of another Toxicroak.");
    case SPECIES_YANMA:
        return COMPOUND_STRING(
            "Yanma skims the old gauge.\n"
            "Its wings briefly draw rings\n"
            "on the water beneath it.");
    case SPECIES_YANMEGA:
        return COMPOUND_STRING(
            "When Yanmega clears the reeds,\n"
            "the loose boards on the walk\n"
            "rattle in its wake.");
    case SPECIES_TRUBBISH:
        return COMPOUND_STRING(
            "Trubbish gathers torn sacks\n"
            "by the quarry cart track.\n"
            "Crews knot their own shut.");
    case SPECIES_GARBODOR:
        return COMPOUND_STRING(
            "Quarry crews leave it room.\n"
            "A full cart can pass unnoticed\n"
            "if the wind is right.");
    case SPECIES_GRIMER:
        return COMPOUND_STRING(
            "At CINDER QUAY, a purple trail\n"
            "sometimes marks the rocks\n"
            "that the last tide uncovered.");
    case SPECIES_MUK:
        return COMPOUND_STRING(
            "Muk settles where the dock\n"
            "pilings slow the tide.\n"
            "Boats steer around that patch.");
    case SPECIES_LITWICK:
        return COMPOUND_STRING(
            "A small flame can be seen\n"
            "between the bricks left in\n"
            "the old kiln after dark.");
    case SPECIES_LAMPENT:
        return COMPOUND_STRING(
            "It drifts above the kiln door.\n"
            "Workers reckon it can tell\n"
            "when the fire has gone cold.");
    case SPECIES_CHANDELURE:
        return COMPOUND_STRING(
            "Five lights hang in the ruins.\n"
            "Count them again before\n"
            "you follow them inside.");
    case SPECIES_SALANDIT:
        return COMPOUND_STRING(
            "Salandit slips into gaps\n"
            "between bricks still warm\n"
            "from the afternoon sun.");
    case SPECIES_SALAZZLE:
        return COMPOUND_STRING(
            "Its tracks end at a wall\n"
            "of warm bricks. There is\n"
            "usually a gap higher up.");
    case SPECIES_BALTOY:
        return COMPOUND_STRING(
            "Kiln workers see Baltoy\n"
            "spin in the clay dust.\n"
            "It seldom leaves a mark.");
    case SPECIES_CLAYDOL:
        return COMPOUND_STRING(
            "A shadow crosses a clay bank\n"
            "even when the path is empty.\n"
            "Claydol rarely touches down.");
    case SPECIES_MISDREAVUS:
        return COMPOUND_STRING(
            "When fog covers the walk,\n"
            "its call makes the lamps\n"
            "seem farther off than they are.");
    case SPECIES_MISMAGIUS:
        return COMPOUND_STRING(
            "Keep the next lamp in sight.\n"
            "In the fog, one of its calls\n"
            "can sound like three.");
    case SPECIES_DRIFLOON:
        return COMPOUND_STRING(
            "In a still patch of fog,\n"
            "Drifloon tugs gently at\n"
            "the ends of the mooring ropes.");
    case SPECIES_DRIFBLIM:
        return COMPOUND_STRING(
            "One gust can carry it past\n"
            "every lamp on the walk.\n"
            "It waits for the wind to turn.");
    case SPECIES_KLINK:
        return COMPOUND_STRING(
            "A pair of gears clicks\n"
            "among the loose machinery.\n"
            "The sound stops if you look.");
    case SPECIES_KLANG:
        return COMPOUND_STRING(
            "The yard falls quiet at dusk.\n"
            "Klang keeps turning after\n"
            "the other gears stop.");
    case SPECIES_KLINKLANG:
        return COMPOUND_STRING(
            "Its steady whir is hard\n"
            "to pick out while the cranes\n"
            "at WRACKFORD are working.");
    case SPECIES_VOLTORB:
        return COMPOUND_STRING(
            "A round case without a latch\n"
            "gets left where it lies.\n"
            "The yard crews know that one.");
    case SPECIES_ELECTRODE:
        return COMPOUND_STRING(
            "The dock workers heard a pop\n"
            "all the way from the yard.\n"
            "Nobody went to check twice.");
    case SPECIES_PAWNIARD:
        return COMPOUND_STRING(
            "Pawniard scrapes rust from\n"
            "its blades on the yard rails.\n"
            "The fresh lines catch the sun.");
    case SPECIES_BISHARP:
        return COMPOUND_STRING(
            "On the climb to the League,\n"
            "a Bisharp with a crest\n"
            "can hold a bend on its own.");
    case SPECIES_KINGAMBIT:
        return COMPOUND_STRING(
            "Three fallen challengers\n"
            "are enough to draw notice\n"
            "when this Pokémon rises.");
    case SPECIES_BRONZOR:
        return COMPOUND_STRING(
            "A round glint among the ore\n"
            "can vanish into the shadows\n"
            "before the mine lamp swings.");
    case SPECIES_BRONZONG:
        return COMPOUND_STRING(
            "Its low note carries farther\n"
            "than a hammer strike.\n"
            "Miners listen for the echo.");
    case SPECIES_MAWILE:
        return COMPOUND_STRING(
            "Mawile waits on a ledge\n"
            "above the copper track.\n"
            "Give it room to turn around.");
    case SPECIES_SNORUNT:
        return COMPOUND_STRING(
            "Its tracks cross the pass\n"
            "and collect by the stones\n"
            "where the wind drops.");
    case SPECIES_GLALIE:
        return COMPOUND_STRING(
            "From down the slope it looks\n"
            "like a dark rock in the snow.\n"
            "Then the rock turns to look.");
    case SPECIES_FROSLASS:
        return COMPOUND_STRING(
            "Snow can soften every sound\n"
            "on CLOUDSTEP PATH.\n"
            "Sometimes a voice carries.");
    case SPECIES_SKIDDO:
        return COMPOUND_STRING(
            "The tufts it pulls up\n"
            "leave little brown patches\n"
            "beside the moorland path.");
    case SPECIES_GOGOAT:
        return COMPOUND_STRING(
            "Gogoat knows which ridge\n"
            "sheds the wind. Skiddo\n"
            "follow it up at dusk.");
    case SPECIES_SWABLU:
        return COMPOUND_STRING(
            "A flock settles along the\n"
            "moor fence once the posts\n"
            "have dried in the sun.");
    case SPECIES_ALTARIA:
        return COMPOUND_STRING(
            "Its song carries down the\n"
            "ridge to the road below.\n"
            "The fog dulls it first.");
    case SPECIES_FLABEBE:
        return COMPOUND_STRING(
            "A red flower crossing the\n"
            "moor without a stem often\n"
            "has a passenger underneath.");
    case SPECIES_FLOETTE:
        return COMPOUND_STRING(
            "Floette keeps to the lee\n"
            "of the ridge when the wind\n"
            "blows across the moor.");
    case SPECIES_FLORGES:
        return COMPOUND_STRING(
            "The sheltered side of the\n"
            "moor stays in flower longer\n"
            "where Florges makes its home.");
    case SPECIES_CUBCHOO:
        return COMPOUND_STRING(
            "A trail of damp pawprints\n"
            "leads to the warmer end\n"
            "of the old icehouse.");
    case SPECIES_BEARTIC:
        return COMPOUND_STRING(
            "Beartic rests where the\n"
            "icehouse floor stays cold.\n"
            "Its claws scratch the stone.");
    case SPECIES_ABSOL:
        return COMPOUND_STRING(
            "It watches the weather\n"
            "from an upper ledge on\n"
            "the road to the League.");
    default:
        return NULL;
    }
}

#endif // GUARD_MERIDIAN_POKEDEX_DESCRIPTIONS_H
