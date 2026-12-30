# Development roadmap

All eleven specifications are documented. The [audit](DESIGN_AUDIT.md) and [capacity report](CAPACITY.md) inform these gates. [Task 003A](TASK_003.md) implements versioned state and strict trainer lookup for review. The next gate is 003B selection and battle entry. Use separate reviewed changes for each independent increment. Preserve a working baseline and report test failures at each gate.

## Exit checks by milestone

| Milestone | Independently testable increment and exit condition |
| --- | --- |
| 0–1 | Historical setup and fork safeguards. Verify head, default build, baseline failures and no binary publication. |
| 2 | Check domain references, registers, roster arithmetic and evidence. Owner reviews documentation before merge. |
| 3 | Fresh-save version and recovery contract → trainer IDs and flag audit → locked difficulty → partner assignment → starter moves → one trainer fixture. Demonstrate all nine combinations with save and reload. |
| 4A | Bramblewick spawn, home, laboratory access and an early route. Include the Bramblewick field ability explanation. Walk all connections and return after saving. |
| 4B | Noninteractive Finn and Absol rescue before a gift. Confirm empty-party safety, no identity leak and one-time scene. |
| 4C | Elowen, Ash, Cade and Luca. Recheck all partner assignments, cancellation and duplicate prevention. |
| 4D | Woodland and spring disturbance, distinct encounters, healing, return shortcuts and Mossmere. Check all 18 types before Rowan, including Aron, Swinub and Applin. Test loss, backtracking, reload and ordinary team viability. |
| 4E | Rowan’s Gym. Verify battle policy, optional caps, XP sharing and manual challenge starts. Verify three parties, first badge, non-missable U-turn and no mandatory rare counter. Play through all nine paths in emulator and measure resource deltas. |
| 5 | One settlement and connecting route per increment through Gyms 2–4. Check traversal gates, quest returns and all difficulty variants. |
| 6 | Test Gyms 5–8 individually. Unlock Mega Evolution between 5 and 6. Separately test five final starter branches, delayed evolution, item loss, then the Foundation climax. |
| 7 | Victory Road, each League party, ordinary Absol to Mega Absol, Finn reveal, Hall of Fame and first credits. Verify post-League save returns. |
| 8 | Reconcile 90–110 additional species, including redistributed families. Test each biome and shortcut, then seal objectives, Echo eligibility, guardian trial, capture retries and both ending states. |
| 9 | Separate rematches, hidden opponent and optional rewards. Isolate New Game Plus until migration and failure recovery pass on copied saves. |
| 10 | Replay every path, verify path-aware solo completion and rewards, performance and budgets, compare regression results and review asset provenance. |

Before large-scale implementation, prepare the [regional overview, connectivity graph and map register](REGION_AND_MAPS.md) and review the graph. Check Porymap and the installed engine limits. Dates, release scope and precise demo boundary remain open.

## Development sequence

The following establishes the intended development sequence.

Exact task boundaries may be adjusted following technical investigation.

### Milestone 0 — Technical setup

Status: Initial setup completed.

**Established**

* GitHub repository.
* Development branch.
* Build environment.
* Successful baseline ROM compilation.
* Emulator testing.
* Verified initial test modification.
* Codex environment.

Existing technical limitations and baseline test failures must remain documented.

### Milestone 1 — Repository foundation

Status: Initial foundation completed.

**Established through Tasks 001 and 001A**

* Project documentation structure.
* Repository guidance.
* Development safety requirements.
* AI-assisted development boundaries.
* Build workflow safety changes.

Preserve these safeguards.

### Milestone 2 — Master design documentation

**Status** — Prepared for owner review.

**Original ten specifications**

1. Core game identity.
2. World history and storyline.
3. Characters and the Aether Foundation.
4. Legendary starters and evolution mechanics.
5. Gym Leaders and difficulty.
6. Elite Four and Champion Finn.
7. Regional Pokédex and encounters.
8. Region, towns and maps.
9. The Hollow and post-game.
10. Gameplay systems and development roadmap.

Specification 11 adds [Eternyx and the final chapter](MYTHICAL_GUARDIAN.md) to the original ten specifications.

The documentation must distinguish approved decisions from working proposals and unresolved requirements.

### Milestone 3 — Technical investigation and core systems

**Investigate and establish the implementation approach for**

* Legendary starter selection.
* Starter exclusivity.
* Companion starter assignments.
* Custom progression-based evolutions.
* Unique evolution items.
* Legendary starter learnsets.
* Difficulty selection.
* Trainer difficulty configurations.
* Required save flags.
* Progression state.
* Existing expansion feature support.

Develop and test these systems in manageable tasks.

Do not attempt to implement every gameplay feature simultaneously.

### Milestone 4 — First playable Eternal Rune demonstration

Create a playable opening section.

**Target scope**

* Original Bramblewick map.
* Player starting environment.
* Opening wild Pokémon encounter.
* Finn and Absol rescue sequence.
* Professor Elowen’s laboratory.
* Legendary starter selection.
* Ash, Cade and Luca introductions.
* Correct companion starter assignments.
* Initial wild Pokémon encounters.
* Early routes.
* First environmental disturbances.
* Mossmere.
* Rowan’s Gym. Verify battle policy, optional caps, XP sharing and manual challenge starts.

The demonstration should be playable in the owner’s GBA emulator.

**This milestone should establish reusable systems for**

* Map creation.
* Event scripting.
* NPC interactions.
* Wild encounters.
* Trainer battles.
* Story progression.
* Gym progression.
* Difficulty behaviour.

Prioritise stability and a recognisable Eternal Rune identity.

### Milestone 5 — Early and middle adventure

**Expand the playable region through**

* Flintfall.
* Verdant City.
* Tidecross.
* Gyms 2–4.
* Connecting routes.
* Additional encounters.
* Companion story development.
* Aether Foundation introduction.
* Increasing environmental disturbances.

Implement relevant traversal and evolution systems as required.

### Milestone 6 — Late adventure

**Expand through**

* Cindervale.
* Frosthollow.
* Runehaven.
* Aevora City.
* Gyms 5–8.
* Advanced exploration.
* Ancient historical discoveries.
* Legendary starter final evolutions.
* Aether Foundation escalation.
* Main storyline climax.

Preserve the player’s central role.

### Milestone 7 — Pokémon League

**Implement**

* Victory Road.
* Pokémon League complex.
* Elite Four.
* Champion Finn.
* Mega Absol.
* Champion identity reveal.
* Hall of Fame.
* Main-game completion state.

Validate all three difficulty settings.

### Milestone 8 — The Hollow

**Implement the major underground environments**

* Verdant Depths.
* Stillwater Basin.
* Emberheart.
* Frostveil.
* Lost City.
* Deep Ruins.

**Add**

* Underground encounters.
* Ancient discoveries.
* Optional exploration.
* Post-game story content.
* Selected legendary encounters.
* Eternyx’s awakening and restoration finale. Validate the proposed trial, optional capture and credits against [Specification 11 §§16–18](MYTHICAL_GUARDIAN.md) before implementation.
* Echo Trial.

Develop the underground world in manageable environmental milestones.

### Milestone 9 — Advanced post-game systems

**Implement approved versions of**

* Gym Leader rematches.
* Pokémon League rematches.
* Secret level-100 opponent.
* Post-game rewards.
* Additional optional challenges.
* New Game Plus.

### Milestone 10 — Final testing, balancing and polish

**Complete comprehensive validation of**

* All starter paths.
* All difficulty settings.
* Main storyline.
* Optional quests.
* Encounter availability.
* Evolution accessibility.
* Pokédex completion.
* Trainer battles.
* Mega Evolution.
* Post-game progression.
* Echo Trial.
* New Game Plus.
* Save stability.
* Emulator compatibility.
* Visual consistency.
* Audio.
* Dialogue.
* Performance.
* ROM capacity.

Address bugs and gameplay balance before declaring the project complete.

## Project scope management

Pokémon Eternal Rune is intended to be a substantial original fan-game adventure.

A potential playtime of approximately 50–100 hours has been discussed as an ambition.

This is not a guaranteed development outcome or fixed acceptance criterion.

**Prioritise**

* A complete and coherent adventure.
* Stable gameplay.
* Meaningful exploration.
* Strong storytelling.
* Balanced battles.
* Distinctive environments.
* Substantial post-game content.

Avoid artificially extending playtime through repetitive grinding or unnecessary travel.

Additional features should not prevent completion of essential milestones.

## Review gates

Use the [decision register](DESIGN_DECISIONS.md) at each milestone and the [technical requirements](TECHNICAL_REQUIREMENTS.md) for implementation checks.
