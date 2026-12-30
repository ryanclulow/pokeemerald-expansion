# Outstanding design decisions

Specification 10 §32 · Each decision links to its detailed document. Timing is a planning recommendation based on the [roadmap](ROADMAP.md). Resolve decisions as the affected work approaches. Approval of a feature leaves the indicated details open.

| Decision | Current proposal | Approval status | Dependencies | Suggested decision timing |
| --- | --- | --- | --- | --- |
| [Eternyx encounter](MYTHICAL_GUARDIAN.md) | Two phases, 85/90/95 | Proposed | Flags, retries, shiny persistence and save safety | Before milestone 8 |
| [Sanctuary and ending](POST_GAME.md) | Sanctuary of Eternity and second credits | Proposed | Map links, restoration puzzles, event order, cutscenes and assets | Before milestone 8 |
| [Final regional Pokédex](REGIONAL_POKEDEX.md) | 250–300 individual species | Target | Family expansion, boss and exclusion checks | Before encounter tables, starting at 4 |
| [Final Hollow Pokédex](REGIONAL_POKEDEX.md) | About 90 additional species | Target | Surface overlap and forms | Before 8 |
| [Draven’s Flygon replacement decision](GYM_LEADERS.md) | Noivern for Flygon on Normal and Difficult | Pending conflict | Trapinch family exclusion and boss review | Before Draven in 6 |
| [Final regional map and route graph](REGION_AND_MAPS.md) | Crescent mainland, branching paths | Layout pending | Overview, traversal and map register | Opening at 4, graph before large-scale work |
| [Complete companion teams](CHARACTERS.md) | Keep locked partners and independent arcs | Teams pending | Starter allocation, encounters and difficulty | Before each battle from 4 |
| [Exact main-story climax](STORY.md) | Player and partner avert immediate catastrophe | Details pending | Foundation arcs and guardian history | Before climax in 6 |
| [Final legendary starter evolution event locations](LEGENDARY_STARTERS.md) | Northern progression between Gyms 6 and 7 | Sites pending | Ruins, items and story gates | Before 6 |
| [Silvally’s Echo Trial reward](POST_GAME.md) | Comparable reward respecting Memories | Pending | RKS System and balance | Before trial in 8 |
| [Echo Trial form-conversion implementation](LEGENDARY_STARTERS.md) | One optional conversion within family | Method pending | Persistent data, moves and save flags | Prototype before 8 |
| [Additional legendary Pokémon selection](POST_GAME.md) | Optional discoveries in The Hollow | Roster pending | Habitat and starter exclusivity | Before 8 |
| [Secret opponent identity](POST_GAME.md) | Red or original Kanto Ash | Pending | Story distinction and rewards | Before 9 |
| [New Game Plus carryover rules](POST_GAME.md) | No carryover chosen | Pending | Save safety and exclusivity | Before 9 |
| [Final difficulty restrictions](DIFFICULTY_SETTINGS.md) | Switch, Set, Set and tiered bag access | Proposed | AI, interface and playtests | Investigate at 3, before enforcement |
| [Level-cap system](DIFFICULTY_SETTINGS.md) | Optional caps, XP limits, obedience or none | Pending | Evolution thresholds and training | Before progression tuning at 4 |
| [Experience Share configuration](GAMEPLAY_SYSTEMS.md) | Evaluate training options in §12 | Proposed | XP curve, caps and exploration | Before demo balancing at 4 |
| [Mega Evolution availability](GAMEPLAY_SYSTEMS.md) | Finn’s Mega Absol intended, access undecided | Feature approved | Stones, generation rules and support | Before first unlock or League test |
| [Traversal mechanics](GAMEPLAY_SYSTEMS.md) | Evaluate alternatives to mandatory HM slots | Pending | Route gates and party flexibility | Before route graph review |
| [Shiny rate](GAMEPLAY_SYSTEMS.md) | 1 in 2,048 | Proposed | Encounter systems and modifiers | Before shiny configuration |
| [Quality-of-life feature selection](GAMEPLAY_SYSTEMS.md) | Evaluate §13 candidates individually | Proposed | Engine support and unlock pacing | Before each feature |
| [Gym and League rematch configurations](POST_GAME.md) | Six-member teams and provisional League levels | Proposed | Hollow progress, AI and rewards | Before 9 |
| [Optional quest systems](GAMEPLAY_SYSTEMS.md) | Optional activities and possible quest log | Tracking pending | Flags, interface and rewards | Before first quest |

## Audit additions

| Decision and reference | Current proposal | Status | Dependency | Resolve by |
| --- | --- | --- | --- | --- |
| [Legacy save policy](TASK_003.md) | Separate development fixtures, explicit handling of unset data | Pending | Flag and migration audit | 003A |
| [Trainer IDs and modes](FEASIBILITY.md) | Audit retiring old IDs before extending defeat storage | Technical review | Save layout and generator mapping | 003A–B |
| [Opening](STORY.md) | Finn’s scripted intervention, attacker and script open | Scene approved | Empty-party test and lab access | 4B |
| [Early encounters](REGIONAL_POKEDEX.md) | Review Aron, Swinub and Applin for four missing types | Proposed | Routes and Rowan testing | 4D |
| [Boss legality](BATTLE_REVIEW.md) | Verify Water Pulse on Pincurchin or propose legal coverage | Evidence missing | Generation policy | Before Tessa |
| [Solo evolution](SPECIES_REGISTER.md) | Paired-trade alternative and Mantyke helper or condition | Method pending | Roster and item locations | Before affected routes |
| [Partner progression](LEGENDARY_STARTERS.md) | Confirm Cosmoem independent moves, solar/lunar names and Memory timing | Pending | XP and item access | Before affected gifts |
| [Completion rules](DESIGN_AUDIT.md) | Exempt unchosen paths and optional conversions | Proposed | National masks and rewards | Before dex design |
| [Companion continuity](CHARACTERS.md) | Shiny Phantump remains a secondary thread with no assumed capture | Outcome pending | Story arcs | Before resolution |
| [Hollow access](POST_GAME.md) | Main exploration after League, earlier access unresolved | Gate details pending | World graph | Before climax |

## Specification 11 — Consolidation review

- **Superseded** — The earlier working identity and open design fields in Specifications 02, 09 and 10 are replaced by [Eternyx’s approved design](MYTHICAL_GUARDIAN.md). Final assets and technical integration remain open.
- **Resolved narrative overlap** — Earlier main-story protection language could imply full repair. The player averts catastrophe first. The damaged barrier becomes self-sustaining only in the Hollow finale.
- **Location clarification** — Deep Ruins was a possible guardian site. The sanctuary is now beneath the Lost City. The exact map link and separate Echo Trial location remain open.
- **Open sequencing question** — Restoration triggers the proposed ending, yet capture opens after restoration and the ending must support both capture states. Decide when the player can attempt capture relative to credits. Never require capture, replay of the trial or automatic New Game Plus.
- **Open completion question** — Determine Pokédex registration and completion accounting separately from story completion. Confirm how one capture per playthrough interacts with future New Game Plus carryover.
