
# POKÉMON ETERNAL RUNE
## Master Development & Design Document

**Region:** Aevora  
**Project status:** In Development  
**Engine:** pokeemerald-expansion  
**Development branch:** eternal-rune-dev  
**Target platform:** Game Boy Advance  

---

## Task 002 review

Eleven specifications are consolidated for owner review. The [executive summary](DESIGN_AUDIT.md) identifies roster, save and battle issues. The default build leaves 6.153 MiB of linked ROM headroom. The full game needs staged measurement.

- [Executive summary and consistency audit](DESIGN_AUDIT.md)
- [Approved decision register](APPROVED.md)
- [Candidate species register](SPECIES_REGISTER.md)
- [Expert move compatibility](BATTLE_REVIEW.md)
- [Measured technical capacity](CAPACITY.md)
- [Feature feasibility matrix](FEASIBILITY.md)
- [Task 003 foundations and proposal](TASK_003.md)
- [Validation report](VALIDATION.md)

## Design reference

Use the [topic index](README.md) to find authoritative subsystem specifications. This document summarises approved direction and points to the outstanding decisions.

- [Story](STORY.md), [characters](CHARACTERS.md), [region](REGION_AND_MAPS.md) and [post-game](POST_GAME.md)
- [Pokédex](REGIONAL_POKEDEX.md), [starters](LEGENDARY_STARTERS.md), [gameplay](GAMEPLAY_SYSTEMS.md) and [difficulty](DIFFICULTY_SETTINGS.md)
- [Gyms](GYM_LEADERS.md), [Elite Four](ELITE_FOUR.md) and [Champion](CHAMPION.md)
- [Roadmap](ROADMAP.md), [changelog](CHANGELOG.md) and [build safety](BUILD_SAFETY.md)
- [Eternyx, the mythical guardian](MYTHICAL_GUARDIAN.md)
- [Technical requirements and risks](TECHNICAL_REQUIREMENTS.md)
- [Outstanding design decisions](DESIGN_DECISIONS.md)

# 1. PROJECT OVERVIEW

## 1.1 Game Concept

Pokémon Eternal Rune is a large-scale Pokémon fan-game set in the original Aevora Region.

The game aims to combine the atmosphere and presentation of traditional Game Boy Advance Pokémon games with the expanded features, quality-of-life improvements and gameplay possibilities of modern Pokémon titles.

The experience will feature an original region, original characters, a substantial storyline, a carefully selected regional Pokédex, legendary Pokémon encounters and an extensive post-game adventure.

The central mystery revolves around an ancient source of energy known as Ancient Power, a vanished civilisation and a hidden underground ecosystem known as The Hollow.

## 1.2 Core Design Goals

- Preserve the traditional Pokémon adventure experience.
- Use a classic GBA visual style.
- Create a large, interconnected region with varied environments.
- Deliver an engaging story with meaningful character development.
- Include Pokémon from Generations I–IX, with selected regional variants.
- Provide eight gyms, an Elite Four and a Champion.
- Make the game enjoyable across multiple playthroughs.
- Include a substantial underground post-game adventure.
- Provide meaningful difficulty options.
- Avoid unnecessary grinding and frustrating mechanics.
- Ensure trade evolutions can be completed in a solo playthrough.

## 1.3 World Structure

The game takes place primarily across one large surface region, Aevora.

The surface adventure leads through eight gym challenges and eventually uncovers the mystery of an ancient civilisation.

The Hollow is a vast underground ecosystem concealed beneath Aevora. The main adventure gradually reveals evidence of The Hollow. Its major environments open after the main story and Pokémon League. Any earlier access remains **Pending**.

The Hollow should feel like a second adventure rather than a collection of ordinary caves.

## 1.4 Scope and Ambition

The intended experience is a substantial Pokémon adventure, with a target of approximately 50–100 hours across the main story and optional content.

This is an ambition rather than a guaranteed playtime. Final scope will depend on what can be implemented reliably within the engine.

---

# 2. PROJECT STATUS

## 2.1 Technical Foundations

Updated from the original baseline. The [changelog](CHANGELOG.md) records the pre-existing starting-money change.

- [x] pokeemerald-expansion repository established.
- [x] Git development branch created: eternal-rune-dev.
- [x] Baseline ROM successfully compiled.
- [x] Original baseline ROM preserved.
- [x] Documentation directory created.
- [x] All eleven design specifications documented.
- [x] Initial starting-money change predates Task 002.
- [ ] First custom Aevora map created.
- [ ] First playable custom introduction.

## 2.2 Development Principles

1. Preserve a known-working baseline.
2. Make changes on the development branch.
3. Build and test regularly.
4. Keep documentation updated as decisions are made.
5. Avoid making several unrelated changes before testing.
6. Maintain backups of important milestones.

# 3. Design Specification 01 — Core game identity and design principles

## 3.1 Approved identity and vision

Pokémon Eternal Rune is an independent, non-commercial Pokémon fan game for Game Boy Advance, built on pokeemerald-expansion on the `eternal-rune-dev` branch. The adventure begins in Bramblewick, Aevora. Professor Elowen is the regional professor. The Aether Foundation is a major antagonistic organisation.

Aevora should feel like a complete original adventure with its own story independent of Emerald’s plot. Combine traditional Pokémon gameplay with modern battles, meaningful exploration and challenging opponents. The player remains the central protagonist throughout. Companions pursue independent journeys with distinct personalities and achievements without overshadowing the player.

## 3.2 Approved adventure

- Offer [Cosmog, Kubfu and Type: Null](LEGENDARY_STARTERS.md) as the three legendary starter choices.
- Centre the [story](STORY.md) on Ancient Power beneath Aevora and the vanished civilisation. Foreshadow The Hollow during the story and open its major environments in the [post-game](POST_GAME.md).
- Feature eight original [Gym Leaders](GYM_LEADERS.md), four original [Elite Four members](ELITE_FOUR.md) and [Champion Finn](CHAMPION.md). Initially conceal the Champion’s identity.
- Include optional exploration, side quests, secrets, challenging battles and New Game Plus.

## 3.3 Approved difficulty and gameplay

[Normal](DIFFICULTY_SETTINGS.md) offers accessible traditional play. Difficult increases tactical challenge. Expert uses coordinated teams, suitable held items, competitive movesets, coverage, abilities and intelligent battle behaviour. Expert opponents may use fully evolved Pokémon earlier than usual. Higher levels alone must never define difficulty.

Use modern official battle mechanics where supported by the expansion and include Mega Evolution. Every obtainable evolutionary line must be completable solo. Existing Pokémon use official moves only. Only the game’s unique original Mythical Pokémon may receive a custom signature move. Balance starter progression throughout the main adventure and limit other legendary availability. See [Gameplay systems](GAMEPLAY_SYSTEMS.md).

## 3.4 Pokédex and visual direction

Curate Pokémon from Generations I–IX with selected regional forms. **Design target** — approximately 300–320 species in the main [regional Pokédex](REGIONAL_POKEDEX.md), plus 90–110 additional Hollow species for approximately 390–430 combined. These targets are flexible. The final numbered roster and count remain **Pending**.

Prioritise early type diversity, distinct encounter tables, Nuzlocke and monotype viability, a balance of one-, two- and three-stage families and rewarding rare encounters.

Use cohesive GBA pixel art, original regional maps, environments and characters, and appropriate visual assets. Pokémon Unbound is a reference for presentation quality and ambition only. Do not copy its assets.

## 3.5 Development principles and first milestone

Preserve approved decisions. Label suggestions **Proposed** and unresolved specifications **Pending**. Flag conflicts for a decision and never treat missing details as approved. Prioritise stable, playable builds. Develop and test in manageable milestones, maintaining the documentation and [changelog](CHANGELOG.md). Preserve upstream attribution and applicable notices. Never publish compiled ROMs automatically, modify `master` or submit changes upstream.

The [first major playable milestone](ROADMAP.md) covers Bramblewick, the opening rescue scene, legendary starter selection, early exploration and the first Gym in Mossmere. The overall playtime estimate in §1.4 remains aspirational.

# 4. Design Specification 02 — World history and main storyline

The [story outline](STORY.md) records the full sequence, including what the player knows at each stage.

## 4.1 Approved history and present-day conflict

An advanced civilisation flourished by extracting Ancient Power beneath Aevora. Overuse upset the region’s natural balance. A catastrophe erased the civilisation from the surface. A unique Mythical guardian sacrificed greatly to seal the power and establish a protective barrier associated with The Hollow. Ruins, inscriptions, structures and artefacts survive, but modern knowledge is incomplete.

Aevora initially seems peaceful and prosperous. Changes in wild Pokémon behaviour, energy fluctuations, environmental disturbances, activity at ruins and underground instability intensify. The cause is initially hidden. The Aether Foundation publicly promotes science, clean energy, technology, conservation and archaeology while secretly exploiting Ancient Power and weakening the protections. Silas believes better understanding, ambition or execution can avert the ancient failure. His determination becomes obsession. Vesper, a manipulative senior executive willing to authorise dangerous operations, eventually betrays him.

## 4.2 Approved opening and partner progression

Before starter selection, a travelling stranger rescues the player in tall grass outside Bramblewick. The short scripted battle gives the player no control and serves no tutorial function. Finn conceals his identity, warns of disturbances and directs the player to Professor Elowen. The meeting should feel natural, without suggesting that the player is a chosen one.

Elowen investigates the disturbances linked to Cosmog, Kubfu and Type: Null. Each Pokémon helps choose a partner among the player, Ash and Cade. Luca receives Charmander. Between Gyms 6 and 7, a story chapter offers the player an optional final evolution tailored to their partner’s background. Level and item requirements still apply. Explain permanent evolution or form choices in advance. See [legendary starters](LEGENDARY_STARTERS.md).

## 4.3 Approved direction for the journey and climax

The Gym Challenge runs alongside the investigation. A natural spring disturbance and Rowan’s observations of Bug Pokémon and woodland changes introduce the mystery gradually. Luca’s recurring shiny Phantump subplot stays secondary. [Companions](CHARACTERS.md) travel independently and reunite at key moments. Gym Leaders contribute local expertise. Elowen investigates and Finn offers occasional guidance as a traveller.

The player connects the disturbances, ruins and Foundation operations. Understanding the guardian and lost civilisation becomes essential as the barrier comes under threat. The player leads the discoveries and victories, averts immediate catastrophe with their partner and stabilises Aevora. The ancient barrier remains weakened until the post-game finale.

## 4.4 Approved League and post-game

After eight Gyms the player challenges the Elite Four. At the League, [Finn](CHAMPION.md) is revealed as Champion, recalling the rescue and later meetings. His ace is Absol. The title battle culminates the player’s growth as a Trainer. [The Hollow](POST_GAME.md) expands the story through distinct ecosystems, ancient structures, rare encounters, challenging battles and new discoveries.

## 4.5 Guardian and open decisions

**Approved under Specification 11** — [Eternyx](MYTHICAL_GUARDIAN.md) is the Dragon/Ghost guardian. Eternal Rune is the sole approved original move.

The [story outline](STORY.md) also identifies unresolved history, rescue details, confrontation, League battles and post-game progression.

# 5. Design Specification 03 — Characters and the Aether Foundation

**Approved** — The player earns their central role through courage, decisions, accomplishments and Pokémon bonds. [Ash, Cade and Luca](CHARACTERS.md) are approximately 12–13. None is the designated closest friend. Ash develops tactical maturity, Cade gains confidence researching alongside Elowen and Luca uses natural empathy. Preserve independent achievements, consistent teams and gradual relationships. Luca catching shiny Phantump remains **Pending**.

**Approved and locked** — Follow the [starter allocations](LEGENDARY_STARTERS.md) throughout the adventure. Elowen studies Type: Null’s Resonance Core. See §6 for its role in evolution.

**Approved** — The Foundation’s credible public work earns trust. Employees may differ in knowledge and support. Silas increasingly disregards warnings. Vesper secretly authorises dangerous operations before the betrayal. Preserve the timing of that betrayal and [Finn’s League reveal](CHAMPION.md). See the [Gym order](GYM_LEADERS.md) and [Elite Four roster](ELITE_FOUR.md).

**Approved concept** — A secluded [post-game Trainer](POST_GAME.md) has a full level-100 team. Identity, location, unlock conditions, team composition and rewards remain **Pending**.

# 6. Design Specification 04 — Legendary starters and evolution mechanics

**Approved and locked** — Choose one level-5 partner under the [allocation table](CHARACTERS.md). Neither unchosen family is obtainable in the same normal playthrough. Protect all five unique evolution items from sale, permanent loss, missed access and incompatible use. Provide recovery, clear descriptions and informed confirmation.

**Approved** — Cosmog can learn Cosmic Power and evolve into Cosmoem at level 20. All final evolutions are optional and require the relevant story chapter between Gyms 6 and 7 as well as the minimum level and item. Explain the outcomes before commitment.

| Partner | Minimum level | Required item | Result | Learn immediately |
| --- | --- | --- | --- | --- |
| Cosmoem | 50 | Solar item | Solgaleo | Sunsteel Strike |
| Cosmoem | 50 | Lunar item | Lunala | Moongeist Beam |
| Kubfu | 40 | Scroll of Darkness | Single Strike Urshifu | Wicked Blow |
| Kubfu | 40 | Scroll of Waters | Rapid Strike Urshifu | Surging Strikes |
| Type: Null | 40 | Resonance Core | Silvally | Multi-Attack |

The Core replaces friendship. Silvally defaults to Normal and can use all 17 reusable Memories. Preserve official stats and abilities, the supplied learnsets and Move Reminder access. Never silently overwrite a move. See [Legendary starters §§4–16](LEGENDARY_STARTERS.md) for exact data, compatibility, protections and future tests.

The [Echo Trial](POST_GAME.md) offers one optional permanent change within the chosen family. **Pending** — Silvally’s reward, conversion details, Cosmoem item names and designs, Cosmoem’s independent learnset, Core recovery details and Memory distribution.

# 7. Design Specification 05 — Gym Leaders and difficulty

**Approved** — Preserve the [eight Gym concepts](GYM_LEADERS.md), story roles and rewards across all difficulty settings. Protect important TM rewards from permanent loss.

| Gym | Location | Leader | Type | Ace | Badge | TM reward |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mossmere | Rowan | Bug | Dustox | Canopy | U-turn |
| 2 | Flintfall | Brockett | Rock | Midday Lycanroc | Bedrock | Rock Tomb |
| 3 | Verdant City | Tessa | Electric | Ampharos | Circuit | Volt Switch |
| 4 | Tidecross | Marin | Water | Milotic | Current | Water Pulse |
| 5 | Cindervale | Ember | Fire | Arcanine | Forge | Flamethrower |
| 6 | Frosthollow | Astrid | Ice | Froslass | Glacier | Ice Beam |
| 7 | Runehaven | Morrigan | Ghost | Aegislash | Relic | Shadow Ball |
| 8 | Aevora City | Draven | Dragon | Dragapult | Sovereign | Dragon Pulse |

[Difficulty](DIFFICULTY_SETTINGS.md) should reward tactics and preparation. Keep every starter path viable with available encounters, items and teaching options. Difficult using the Normal roster one level higher is **Proposed**. Expert aces are two levels above Normal. These opponent levels do not establish player caps.

The Expert sets are working designs. Preserve the approved Heracross Rain Dance strategy where supported. Validate all sets before implementation, especially Anorith with Aqua Jet and Scovillain with Stomping Tantrum. Record corrections for review. Normal and Difficult sets remain **Pending** under delegated design authority. Six-member [post-game rematches](POST_GAME.md) are **Proposed**.

# 8. Design Specification 06 — Elite Four and Champion Finn

**Approved** — After eight Gyms, face the [Elite Four](ELITE_FOUR.md) and [Champion Finn](CHAMPION.md) in this order at the [mountain palace](REGION_AND_MAPS.md).

| Order | Trainer | Speciality | Signature Pokémon |
| --- | --- | --- | --- |
| 1 | Darius | Fighting | Lucario |
| 2 | Selene | Psychic | Gardevoir |
| 3 | Magnus | Steel | Metagross |
| 4 | Nyra | Dark | Kingambit |
| 5 | Finn | Balanced | Absol / Mega Absol |

Finn’s reveal beside Absol recalls the Bramblewick rescue. His six companions remain Swampert, Togekiss, Arcanine, Sceptile, Dragalge and Absol on every difficulty. The intended battle starts Absol in ordinary form and uses supported Mega Evolution on all settings. Only Mega Absol has Magic Bounce here. Ordinary Absol’s ability remains **Pending**.

**Working designs** — Detailed sets require technical validation and playtesting. Target a main-game finish around levels 78–80. Dialogue and [rematches after progress in The Hollow](POST_GAME.md) remain **Proposed**. Apply the approved order and [difficulty rules](DIFFICULTY_SETTINGS.md).

# 9. Design Specification 07 — Regional Pokédex and wild encounters

**Approved** — Target approximately 300–320 individual main-game species including evolutionary stages. Exclude the Zubat, Tentacool, Bagon and Trapinch families from the obtainable regional roster. Include Drilbur’s family, both Nidoran lines and the Tyrunt fossil line. Early requests and their evolutions are listed in [Regional Pokédex §2](REGIONAL_POKEDEX.md). Ensure all 18 types before Rowan and distinct habitats.

**Approved** — [Draven](GYM_LEADERS.md) uses Noivern on Normal and Difficult. Preserve all other slots and levels.

**Approved** — Keep all 15 traditional starter families across the adventure, including possible post-game exclusives. Move suitable [candidates](SPECIES_REGISTER.md) to The Hollow before cutting lines. Ensure all 18 types before Rowan with Aron, Swinub and Applin. Use path-aware solo caught registration, exempting exclusive alternatives, Echo conversion, form collections, shinies and Megas. Exact masks and rewards remain open.

**Approved** — Linking Cords include Shelmet and Karrablast. Provide appropriate evolution items and aquatic Remoraid for Mantyke. Verify other special cases individually.

# 10. Design Specification 08 — Aevora and exploration

**Approved** — Aevora’s roughly crescent-shaped mainland has northern alpine ranges, a central forest basin and fertile plains, western volcanic and mining country, and an eastern coast with waterways and offshore islands. The Hollow forms a distinct underground world. Keep original GBA pixel art readable and technically stable.

Follow the [settlement progression](REGION_AND_MAPS.md) from Bramblewick through eight Gyms, Victory Road and the mountain League. Combine fixed Gym order with branching paths, optional habitats, shortcuts and rewarding revisits. Escalating disturbances must preserve access to essential content or provide alternatives.

**Provisional** — Ancient Forest, Forgotten Pass and Sealed Depths. No entrance to The Hollow is confirmed.

**Pending** — The complete layout requires a regional overview, connectivity graph, map register and route review before large-scale construction. Major underground exploration follows the League. See §11 for the access clarification.

# 11. Design Specification 09 — The Hollow and post-game content

**Approved** — The main adventure gradually reveals evidence of The Hollow. Its major environments open after the main story and Pokémon League. Any earlier access remains **Pending**. This clarifies the earlier late-story wording in §§1.3 and 3.2. Connect Verdant Depths, Stillwater Basin, Emberheart, Frostveil, Lost City and Deep Ruins without imposing a fixed order. Reveal more about the guardian’s barrier and the catastrophe. Specification 11 confirms Eternyx’s name and Dragon/Ghost typing.

The optional [Echo Trial](LEGENDARY_STARTERS.md) offers one permanent conversion within the chosen family per normal playthrough. Protect the original partner and reward. Silvally’s equivalent reward remains **Pending**. The optional secret Trainer has six level-100 Pokémon. Neither Red nor Kanto Ash has been selected.

**Approved feature** — New Game Plus requires explicit confirmation and a clear account of retained and lost progress. Unlocks and carryover remain **Pending**. Preserve starter exclusivity.

**Proposed** — Encounter candidates, rematch plans, progression bands and completion milestones require review. See [Post-game §§1–29](POST_GAME.md) for details and technical checks.

# 12. Design Specification 10 — Gameplay, technical requirements and roadmap

**Approved** — Normal, Difficult and Expert affect major battles. Reward tactical decisions and respect the player’s time. Preserve official Pokémon data and the specified starter exceptions. Support solo evolution, manual Nuzlocke and monotype challenges. Mega Evolution and New Game Plus are approved. Their availability and carryover rules remain open.

**Approved** — Lock [difficulty](DIFFICULTY_SETTINGS.md) at the start. Apply the approved style, healing, held item, AI and boss rules with optional caps in every mode. Protect all evolution windows. Offer switchable party-wide Experience Share, base shiny odds of 1 in 2,048 including shiny eligibility for Eternyx, and player Mega Evolution between Gyms 5 and 6. Preserve Finn’s Mega Absol.

Use [HM-free traversal](GAMEPLAY_SYSTEMS.md) with unlock, permission and party compatibility. Explain custom systems in game and irreversible consequences before confirmation. Support fresh Eternal Rune saves with [version and integrity safeguards](TECHNICAL_REQUIREMENTS.md).

**Pending** — Enforcement details, other training aids, cosmetics and automated challenge modes. No automatic scaling is authorised. Detailed Trainer configurations are delegated. Major creative or balance changes return to the owner.

The [roadmap](ROADMAP.md) covers milestones 0–10. The [technical register](TECHNICAL_REQUIREMENTS.md) includes all nine starter and difficulty combinations. The [Eternyx specification](MYTHICAL_GUARDIAN.md) now governs the guardian’s design. Task 002 merged in PR #2. [Task 003A](TASK_003.md) implements the first technical foundations for review.

## 12.1 Documentation maintenance

The master design documentation must remain a living project reference.

Future approved decisions should be recorded in the appropriate documentation files.

**When a decision changes**

* Update the relevant specification.
* Update affected cross-references.
* Record the reason for the change.
* Identify affected implementation.
* Preserve historical context where useful.

Avoid conflicting duplicate specifications.

Use MASTER_DESIGN.md as the central overview and navigation document.

Detailed subsystem documents should contain the authoritative technical and design requirements for their respective areas.

Do not silently replace established approved decisions.

# 13. Specification 11 — Eternyx and The Hollow’s final chapter

**Approved** — [Eternyx](MYTHICAL_GUARDIAN.md), the Eternal Guardian Pokémon, is a genderless Dragon/Ghost Mythical with Filter, a locked base stat total of 680 and the exclusive special Ghost move Eternal Rune. The Runic Sentinel has violet and shiny gold palettes with identical mechanics.

After the League, the player restores the seals across six ecosystems and frees Eternyx from its sacrifice. [Restoration ends the narrative](STORY.md). Capture is optional, shiny-eligible and limited to one successful acquisition per playthrough. [Optional activities](POST_GAME.md) remain available. New Game Plus requires a deliberate choice.

**Proposed** — A non-capturable trial followed by a separate capture opportunity, levels 85/90/95 and a second credits sequence. See [review notes](DESIGN_DECISIONS.md) and [technical checks](TECHNICAL_REQUIREMENTS.md).
