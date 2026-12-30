# Approved decision register

[Master overview](MASTER_DESIGN.md) · [Outstanding decisions](DESIGN_DECISIONS.md) · [Audit](DESIGN_AUDIT.md)

The linked domain documents govern details. This register records the approved scope of each supplied specification. Examples, preliminary numbers, implementation targets and candidate tables retain their own status. Later explicit decisions take precedence only on the issue they settle.

| Spec | Approved scope | Authority |
| --- | --- | --- |
| 01 | Non-commercial original GBA adventure in Aevora, player-led story, solo play, meaningful difficulty and replay, eight Gyms and League | [Identity and design](MASTER_DESIGN.md), [fork policy](AI_POLICY.md) |
| 02 | Ancient Power, vanished civilisation, guardian sacrifice, opening rescue, Foundation crisis, concealed Champion and post-League continuation | [Story](STORY.md), updated by 09 and 11 |
| 03 | Elowen, Finn, independent Ash, Cade and Luca, Silas and Vesper, locked partner matrix, Luca’s Charmander and secondary shiny Phantump thread | [Cast](CHARACTERS.md) |
| 04 | One level-5 legendary family per normal playthrough. Cosmoem at 20, final opportunities between Gyms 6 and 7 with level and protected item gates, exact moves, Memories and one optional Echo conversion | [Starters](LEGENDARY_STARTERS.md) |
| 05 | Eight leader concepts, order, environments, signatures, badges and TM rewards. Preserve Heracross Rain Dance. Team details below approved concept level remain working designs | [Gyms](GYM_LEADERS.md), [difficulty](DIFFICULTY_SETTINGS.md) |
| 06 | Darius, Selene, Magnus, Nyra then Finn. Finn’s six companions and reveal, Absol as partner with intended Mega ace | [Elite Four](ELITE_FOUR.md), [Champion](CHAMPION.md) |
| 07 | Generations I–IX, curated roster, explicit inclusions and exclusions, solo evolutionary access. Targets are planning goals | [Regional Pokédex §§1–2](REGIONAL_POKEDEX.md) |
| 08 | Crescent mainland, settlement identities, fixed Gym order, optional branches, GBA visual direction and opening demonstration scope | [World](REGION_AND_MAPS.md), [roadmap](ROADMAP.md) |
| 09 | Six Hollow environments, substantial post-game, optional Echo Trial, separate secret full level-100 battle and intentional New Game Plus with save protection | [Post-game](POST_GAME.md) |
| 10 | Normal, Difficult and Expert. Modern official rules where supported, Mega Evolution, manual challenge accessibility, official moves and the sole guardian exception | [Systems](GAMEPLAY_SYSTEMS.md), [technical requirements](TECHNICAL_REQUIREMENTS.md) |
| 11 | Eternyx, Dragon/Ghost, Runic Sentinel, Filter, locked 680 stats, Eternal Rune, specified learnset, compatibility foundation, restoration independent of capture | [Guardian](MYTHICAL_GUARDIAN.md) |

**Repository scope** — Work inside the independent fork. Preserve authorship and licence notices, [build safeguards](BUILD_SAFETY.md) and the original working baseline. No automatic merges or publication of playable binaries.

## Final owner approvals • Task 002

The owner accepts the [capacity baseline](CAPACITY.md) and [audit findings](DESIGN_AUDIT.md). These decisions supersede earlier proposals.

- [Pokédex](REGIONAL_POKEDEX.md) — Flexible targets of 300–320 Aevora and 90–110 additional Hollow species, approximately 390–430 combined. Retain all 15 traditional families, allowing post-game exclusives. Redistribute before removing. Protect boss dependencies and legendary exclusivity. Use solo, path-aware caught registration without alternate paths, conversion or variant collection requirements.
- [Encounters](SPECIES_REGISTER.md) — All 18 types before Rowan, including Aron, Swinub and Applin. Make Remoraid available for Mantyke and track Octillery. Provide Linking Cords including Shelmet and Karrablast, plus suitable evolution items. Check special cases individually.
- [Draven](GYM_LEADERS.md) — Noivern at 61/62 on Normal/Difficult. Keep the Trapinch line excluded.
- [Difficulty](DIFFICULTY_SETTINGS.md) — Lock at the start. Normal, Difficult and Expert use Switch/Set/Set, allowed/two/zero trainer-battle healing uses, standard/advanced/advanced AI and standard/stronger/coordinated bosses. Held items and optional caps are available in all modes. No mandatory caps or blocked evolution windows.
- [Gameplay](GAMEPLAY_SYSTEMS.md) — Switchable party-wide Experience Share, base shiny probability 1 in 2,048, shiny-eligible Eternyx, Mega unlock between Gyms 5 and 6 and Finn’s Mega Absol. Field actions require unlock, permission and a compatible party member without requiring a taught move. Provide contextual prompts, Bramblewick introduction and repeatable help. Explain custom mechanics and warn before permanent choices.
- [Save safety](TECHNICAL_REQUIREMENTS.md) — Fresh Eternal Rune starts, isolated fixtures, versioned saves, safe migration and rejection. Preserve recovery storage. Resolve Block 3 integrity before critical use.
- [Engineering priorities](TASK_003.md) — Verify trainer allocation, variant lookup, persistent state, partner progression, resource use and incremental tests. Retain all major features and defer resource pruning.
