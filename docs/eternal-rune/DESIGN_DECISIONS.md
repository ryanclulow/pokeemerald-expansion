# Outstanding design decisions

Specification 10 §32 · Each decision links to its detailed document. Timing is a planning recommendation based on the [roadmap](ROADMAP.md). Resolve decisions as the affected work approaches. Approval of a feature leaves the indicated details open.

| Decision | Current proposal | Approval status | Dependencies | Suggested decision timing |
| --- | --- | --- | --- | --- |
| [Eternyx encounter](MYTHICAL_GUARDIAN.md) | Two phases, 85/90/95 | Proposed | Flags, retries, shiny persistence and save safety | Before milestone 8 |
| [Sanctuary and ending](POST_GAME.md) | Sanctuary of Eternity and second credits | Proposed | Map links, restoration puzzles, event order, cutscenes and assets | Before milestone 8 |
| [Final regional Pokédex](REGIONAL_POKEDEX.md) | 300–320 distinct species | Target | Family expansion, boss and exclusion checks | Before encounter tables, starting at 4 |
| [Final Hollow Pokédex](REGIONAL_POKEDEX.md) | 90–110 additional species | Target | Surface overlap and forms | Before 8 |
| [Draven’s Noivern](GYM_LEADERS.md) | Moves, ability and item for levels 61/62 | Set pending | Validate coverage and balance | Trainer implementation in 6 |
| [Final regional map and route graph](REGION_AND_MAPS.md) | Crescent mainland, branching paths | Layout pending | Overview, traversal and map register | Opening at 4, graph before large-scale work |
| [Complete companion teams](CHARACTERS.md) | Keep locked partners and independent arcs | Teams pending | Starter allocation, encounters and difficulty | Before each battle from 4 |
| [Exact main-story climax](STORY.md) | Player and partner avert immediate catastrophe | Details pending | Foundation arcs and guardian history | Before climax in 6 |
| [Final legendary starter evolution event locations](LEGENDARY_STARTERS.md) | Northern progression between Gyms 6 and 7 | Sites pending | Ruins, items and story gates | Before 6 |
| [Silvally’s Echo Trial reward](POST_GAME.md) | Comparable reward respecting Memories | Pending | RKS System and balance | Before trial in 8 |
| [Echo Trial form-conversion implementation](LEGENDARY_STARTERS.md) | One optional conversion within family | Method pending | Persistent data, moves and save flags | Prototype before 8 |
| [Additional legendary Pokémon selection](POST_GAME.md) | Optional discoveries in The Hollow | Roster pending | Habitat and starter exclusivity | Before 8 |
| [Secret opponent identity](POST_GAME.md) | Red or original Kanto Ash | Pending | Story distinction and rewards | Before 9 |
| [New Game Plus carryover rules](POST_GAME.md) | No carryover chosen | Pending | Save safety and exclusivity | Before 9 |
| [Battle enforcement](DIFFICULTY_SETTINGS.md) | Confirm counted items, exceptions, style and advanced AI flags | Implementation pending | Verify engine paths | Before enforcement, 3–4 |
| [Optional cap details](DIFFICULTY_SETTINGS.md) | Thresholds, XP overflow and toggle policy | Mechanics pending | Protect 20/40/50 evolution windows | Before tuning at 4 |
| [Party XP](GAMEPLAY_SYSTEMS.md) | Distribution and switch persistence | Tuning pending | Progression and caps | Before demo balancing at 4 |
| [Mega Evolution](GAMEPLAY_SYSTEMS.md) | Acquisition event, Stones and configuration | Details pending | Player unlock between Gyms 5 and 6 | 6 |
| [Field access](GAMEPLAY_SYSTEMS.md) | Ability compatibility, route gates and prompts | Mapping pending | Travel and return graph | Before relevant routes from 4 |
| [Shiny modifiers](GAMEPLAY_SYSTEMS.md) | Rerolls and special encounters | Modifiers pending | Verify 1 in 2,048 base | Before encounter configuration |
| [Quality-of-life feature selection](GAMEPLAY_SYSTEMS.md) | Evaluate §13 candidates individually | Proposed | Engine support and unlock pacing | Before each feature |
| [Gym and League rematch configurations](POST_GAME.md) | Six-member teams and provisional League levels | Proposed | Hollow progress, AI and rewards | Before 9 |
| [Optional quest systems](GAMEPLAY_SYSTEMS.md) | Optional activities and possible quest log | Tracking pending | Flags, interface and rewards | Before first quest |

## Audit additions

| Decision and reference | Current proposal | Status | Dependency | Resolve by |
| --- | --- | --- | --- | --- |
| [Save versioning](TASK_003.md) | Version 1 implemented, future migration pending | Review | Separate fixtures and integrity checks | Before format changes |
| [Trainer IDs and modes](FEASIBILITY.md) | Strict lookup implemented, retirement audit still required per ID | Technical review | Verify battle entry and generated variants | 003B |
| [Opening](STORY.md) | Finn’s scripted intervention, attacker and script open | Scene approved | Empty-party test and lab access | 4B |
| [Early encounters](REGIONAL_POKEDEX.md) | Habitats and balanced rates for all 18 types | Placement pending | Playtest Aron, Swinub and Applin before Rowan | 4D |
| [Boss legality](BATTLE_REVIEW.md) | Verify Water Pulse on Pincurchin or propose legal coverage | Evidence missing | Generation policy | Before Tessa |
| [Solo evolution](SPECIES_REGISTER.md) | Cord distribution, aquatic habitat for Remoraid, Octillery placement and special triggers | Access pending | Mantyke and trade paths | Before affected routes |
| [Partner progression](LEGENDARY_STARTERS.md) | Confirm Cosmoem independent moves, solar/lunar names and Memory timing | Pending | XP and item access | Before affected gifts |
| [Completion implementation](REGIONAL_POKEDEX.md) | Exact path-aware caught masks and rewards | Details pending | Availability by path | Before dex implementation |
| [Companion continuity](CHARACTERS.md) | Shiny Phantump remains a secondary thread with no assumed capture | Outcome pending | Story arcs | Before resolution |
| [Hollow access](POST_GAME.md) | Main exploration after League, earlier access unresolved | Gate details pending | World graph | Before climax |

## Specification 11 — Consolidation review

- **Superseded** — The earlier working identity and open design fields in Specifications 02, 09 and 10 are replaced by [Eternyx’s approved design](MYTHICAL_GUARDIAN.md). Final assets and technical integration remain open.
- **Resolved narrative overlap** — Earlier main-story protection language could imply full repair. The player averts catastrophe first. The damaged barrier becomes self-sustaining only in the Hollow finale.
- **Location clarification** — Deep Ruins was a possible guardian site. The sanctuary is now beneath the Lost City. The exact map link and separate Echo Trial location remain open.
- **Open sequencing question** — Restoration triggers the proposed ending, yet capture opens after restoration and the ending must support both capture states. Decide when the player can attempt capture relative to credits. Never require capture, replay of the trial or automatic New Game Plus.
- **Open completion question** — Specify how Eternyx enters the caught mask independently of story completion. Confirm how one capture per playthrough interacts with future New Game Plus carryover.
