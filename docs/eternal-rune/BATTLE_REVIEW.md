# Expert set compatibility review

[Design audit](DESIGN_AUDIT.md) · [Gyms](GYM_LEADERS.md) · [Elite Four](ELITE_FOUR.md) · [Champion](CHAMPION.md)

The table lists exceptions for all 75 Expert sets. A dash means no exception in that column. For each species and form, compare all four moves against the linked game’s level-up (all levels), teachable and egg lists. “Broader only” means present in the repository’s all_learnables.json but absent from those three lists. “Other” needs another source. Rotom learns its appliance attack through form change (src/party_menu.c and src/data/party_menu.h). Pincurchin’s Water Pulse needs evidence or revision. Neither list establishes simultaneous legality for a specific official generation. Opponent sets can be authored separately. Do not automatically substitute moves.

Reproduction on the audited build uses the ELF gSpeciesInfo symbol, species IDs from include/constants/species.h, 264-byte ARM records and offsets 24 (three 16-bit ability slots), 148, 152 and 156 (level, teachable and egg pointers). Subtract 0x08000000 from ROM pointers. Stop at move 0xFFFF, reading move/level pairs for level lists and 16-bit IDs otherwise. Normalise spacing and punctuation, matching explicit forms. Recompute layout and addresses after any rebuild.

| Trainer | Expert Pokémon | Broader only | Other |
| --- | --- | --- | --- |
| Rowan | Spidops | — | — |
| Rowan | Ninjask | — | — |
| Rowan | Heracross | — | — |
| Rowan | Vivillon | — | — |
| Rowan | Dustox | Struggle Bug | — |
| Brockett | Gigalith | Bulldoze | — |
| Brockett | Lileep | — | — |
| Brockett | Anorith | — | — |
| Brockett | Drednaw | — | — |
| Brockett | Midday Lycanroc | — | — |
| Tessa | Pincurchin | Spikes | Water Pulse |
| Tessa | Alolan Raichu | Psyshock, Grass Knot | — |
| Tessa | Rotom-Mow | Volt Switch, Will-O-Wisp | Leaf Storm |
| Tessa | Magneton | Volt Switch | — |
| Tessa | Ampharos | — | — |
| Marin | Pelipper | Scald, U-turn | — |
| Marin | Ludicolo | — | — |
| Marin | Barraskewda | Poison Jab | — |
| Marin | Lanturn | Volt Switch, Scald | — |
| Marin | Gastrodon | Yawn | — |
| Marin | Milotic | Scald, Haze | — |
| Ember | Torkoal | Stealth Rock | — |
| Ember | Scovillain | Stomping Tantrum | — |
| Ember | Houndoom | Dark Pulse | — |
| Ember | Rotom-Heat | Volt Switch, Will-O-Wisp | Overheat |
| Ember | Ceruledge | — | — |
| Ember | Arcanine | Morning Sun, Wild Charge | — |
| Astrid | Alolan Ninetales | Moonblast, Encore | — |
| Astrid | Mamoswine | Icicle Crash, Stone Edge | — |
| Astrid | Cetitan | Belly Drum | — |
| Astrid | Weavile | Ice Spinner, Knock Off, Low Kick | — |
| Astrid | Rotom-Frost | Volt Switch | Blizzard |
| Astrid | Froslass | — | — |
| Morrigan | Runerigus | Stealth Rock, Will-O-Wisp, Memento | — |
| Morrigan | Trevenant | Poltergeist | — |
| Morrigan | Gengar | Focus Blast | — |
| Morrigan | Mimikyu | Drain Punch | — |
| Morrigan | Skeledirge | Slack Off | — |
| Morrigan | Aegislash | Flash Cannon | — |
| Draven | Garchomp | Stealth Rock, Dragon Tail, Fire Fang | — |
| Draven | Hisuian Goodra | Flash Cannon, Draco Meteor | — |
| Draven | Hydreigon | Draco Meteor, Dark Pulse, U-turn | — |
| Draven | Dragonite | Ice Spinner | — |
| Draven | Archaludon | Body Press, Dragon Pulse | — |
| Draven | Dragapult | — | — |
| Darius | Mienshao | Close Combat, Knock Off | — |
| Darius | Hawlucha | Close Combat, Acrobatics | — |
| Darius | Annihilape | Drain Punch | — |
| Darius | Kommo-o | Aura Sphere, Flash Cannon | — |
| Darius | Gallade | — | — |
| Darius | Lucario | — | — |
| Selene | Indeedee — Female | — | — |
| Selene | Armarouge | Energy Ball, Aura Sphere | — |
| Selene | Hatterene | Psyshock, Draining Kiss, Mystical Fire | — |
| Selene | Reuniclus | Focus Blast | — |
| Selene | Alakazam | Focus Blast, Encore | — |
| Selene | Gardevoir | Trick | — |
| Magnus | Skarmory | Roost, Body Press | — |
| Magnus | Excadrill | Iron Head | — |
| Magnus | Empoleon | Flash Cannon, Grass Knot | — |
| Magnus | Scizor | U-turn, Close Combat | — |
| Magnus | Corviknight | Body Press, Roost | — |
| Magnus | Metagross | — | — |
| Nyra | Grimmsnarl | Parting Shot | — |
| Nyra | Krookodile | Knock Off, Stone Edge, Gunk Shot | — |
| Nyra | Zoroark | Dark Pulse | — |
| Nyra | Mandibuzz | Foul Play, Roost, U-turn | — |
| Nyra | Meowscarada | — | — |
| Nyra | Kingambit | Sucker Punch | — |
| Finn | Swampert | Flip Turn, Stealth Rock | — |
| Finn | Togekiss | Roost | — |
| Finn | Arcanine | Will-O-Wisp, Morning Sun | — |
| Finn | Sceptile | Dragon Pulse, Focus Blast | — |
| Finn | Dragalge | Draco Meteor, Flip Turn | — |
| Finn | Absol | — | — |
