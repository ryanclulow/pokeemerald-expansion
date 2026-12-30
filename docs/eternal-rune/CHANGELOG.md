# Eternal Rune changelog

## Unreleased — Task 003A

- Added [versioned difficulty storage](TECHNICAL_REQUIREMENTS.md), one-time confirmation and strict trainer and partner lookup. The inherited opening still leaves the mode unset.
- Guarded save loading and writes against unsupported state and damaged sectors. Added disposable flash and trainer checks. See [validation](VALIDATION.md).

## Task 002 (merged)

- Incorporated owner approvals for roster targets, Noivern, completion, early habitats, difficulty, party XP, shiny odds, traversal, in-game guidance, solo evolution, Mega timing and save safety. Updated the Task 003 proposal and kept encounter allocation open.
- Consolidated eleven specifications. Added the [audit](DESIGN_AUDIT.md), decision registers, roster and move evidence, [capacity](CAPACITY.md), [feature matrix](FEASIBILITY.md), [next task proposal](TASK_003.md) and [validation](VALIDATION.md). No gameplay changes or ID allocations.

- [Specification 11](MYTHICAL_GUARDIAN.md) confirms Eternyx as the permanent name, approves the guardian design and distinguishes the main-story victory from the final restoration. Encounter implementation remains proposed.
- Recorded Specification 10, the [roadmap](ROADMAP.md), [technical requirements](TECHNICAL_REQUIREMENTS.md), [guardian brief](MYTHICAL_GUARDIAN.md) and [outstanding decisions](DESIGN_DECISIONS.md).
- Recorded [Specification 09](POST_GAME.md), clarifying Hollow access, partner protections, replay safeguards and provisional post-game progression.
- Recorded [Specification 08](REGION_AND_MAPS.md), including settlement profiles, exploration principles, provisional locations and pre-construction requirements.
- Recorded [Specification 07](REGIONAL_POKEDEX.md), preserving all encounter candidates, explicit roster decisions and the original Draven/Flygon conflict (now resolved).
- Recorded [Specification 06](ELITE_FOUR.md), including [Finn’s team and reveal](CHAMPION.md), working battle sets, proposed rules and rematches.
- Recorded [Specification 05](GYM_LEADERS.md), including Gym concepts, rewards, progression, working battle sets and future validation requirements.
- Recorded [Specification 04](LEGENDARY_STARTERS.md), including exact learnsets, evolution conditions, item protections, Memories, Echo Trial and future testing requirements.
- Recorded [Specification 03](CHARACTERS.md), locked starter allocations, Gym and Elite Four rosters, Foundation profiles and the optional post-game opponent concept.
- Recorded [Specification 02](STORY.md), including ancient history, the main story, League reveal and post-game transition. Separated guardian proposals from approved narrative decisions.
- Recorded [Specification 01](MASTER_DESIGN.md), including project identity, adventure, battle design, Pokédex target, visual direction and first playable milestone.
- Added dedicated Elite Four, Champion, difficulty and gameplay pages. Documentation only.

## Unreleased — Task 001A

- Removed the automatic Emerald ROM upload, limited CI token access and retained builds and tests.
- Added the [workflow audit and merge procedure](BUILD_SAFETY.md) and indexed the project pages for documentation validation.

## Unreleased — Task 001

- Added contributor instructions and a [design index](README.md) with topic notes, open decisions and a roadmap.
- Documented the [fork AI policy](AI_POLICY.md) and preserved upstream submission restrictions.
- Preserved the original master design and game behavior.

## Earlier development branch changes

- Enabled automatic builds for Eternal Rune and updated the workflow (`19d99befe8`, `955e465537`).
- Raised starting money from 3,000 to 10,000 in [new game initialization](../../src/new_game.c) (`15189e84db`).
- Added the [master development bible](MASTER_DESIGN.md) (`5d10c40af3`).
