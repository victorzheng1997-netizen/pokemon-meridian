# Gym level curve

## Phase 5 Gym teams

The first pass uses Emerald's first-battle level spread and party size for all eight Leaders. Meridian keeps its existing aces and type themes. Each existing junior gets the levels and party size of one individual Emerald Gym trainer. This keeps the juniors in their current Gym cells and uses Meridian's existing single-battle format in Highmoor. [Emerald trainer parties](https://github.com/pret/pokeemerald/blob/8cf518839e529eeb2477905ede1df7213ac134b8/src/data/trainer_parties.h) · [Emerald trainer-to-party assignments](https://github.com/pret/pokeemerald/blob/8cf518839e529eeb2477905ede1df7213ac134b8/src/data/trainers.h)

| Badge | Leader | Previous ace | New party in data order | Juniors and Pokémon levels |
| --- | --- | ---: | --- | --- |
| 1 · Shoal | Gemma | 11 | Roggenrola 12, Binacle 12, Rockruff 15 | Cole 10, Ellis 8/8, Nava 8/8 |
| 2 · Reed | Isla | 16 | Shroomish 16, Lombre 16, Roselia 19 | Taiga 13, Sorrel 13, Mallow 13 |
| 3 · Kiln | Tilda | 20 | Growlithe 20, Numel 20, Carkol 22, Torkoal 24 | Kit 23, Pyra 23, Clay 22/22 |
| 4 · Signal | Orrin | 23 | Staravia 24, Linoone 24, Noctowl 26, Loudred 29 | Mara 17/17, Rue 17/17, Nico 17/17 |
| 5 · Dock | Renn | 27 | Pelipper 27, Lombre 27, Palpitoad 29, Drednaw 31 | Leda 26, Iva 26, Orla 26 |
| 6 · Copper | Halda | 32 | Flaaffy 29, Chinchou 29, Magneton 30, Dedenne 31, Manectric 33 | Luce 27/27/27, Coil 29/29, Mica 29/29, Ohm 30 |
| 7 · Summit | Corwin | 37 | Pelipper 41, Corvisquire 41, Swellow 42, Staraptor 42 | Nila 36, Finch 36, Shear 36, Kite 36, Eider 36 |
| 8 · Glacier | Petra | 42 | Abomasnow 41, Piloswine 41, Vanillish 43, Froslass 43, Walrein 46 | Skye 35/37/39, Elsie 39/39, Neve 39/39, Ross 39/39, Vail 40 |

Junior matches in table order are Josh, Tommy and Marc in Rustboro, then Takao, Jocelyn and Laura in Dewford. Cinder uses Cole, Danielle and Jeff from Lavaridge. Bellmouth uses Kirk, Shawn and Ben from Mauville. Wrackford uses Randall, Jody and Mary from Petalburg. Copperhold uses Jared, Edwardo, Flint and Humberto from Fortree. Highmoor uses Preston, Virgil, Blake, Hannah and Samantha from Mossdeep. Coldrun uses Olivia, Crissy, Tiffany, Annika and Andrea from Sootopolis.

Added party slots use the pinned engine's Gen 9 species data, learnsets and abilities, with no custom stat values. The next piece tunes route trainers and wild levels around these teams, updates the [level-curve model](../scripts/level-curve.py) and runs the [earned pacing matrix](phase5/GYM_CURVE_NEON_QA.md).

See the [Badge 4–8 archive](BADGE_LEVEL_CURVE_ARCHIVE.md#historical-badge-48-baseline) for earlier models, tuning and playthrough evidence.
