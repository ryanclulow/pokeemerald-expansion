# Task 003 proposal • Persistent starter and difficulty foundation

**Awaiting owner approval.** Target the smallest testable core for [milestone 4](ROADMAP.md). A controlled development entry point and fixtures are sufficient. Do not build the region, final encounters, global species changes, New Game Plus or full battle policies here.

## Entry conditions

Start a separate branch from the reviewed development head after owner approval. Record the build, inherited failures and a disposable save fixture. Support new Eternal Rune playthroughs. Original Emerald saves require no compatibility. Use separate fixtures and apply the [save contract](TECHNICAL_REQUIREMENTS.md) before new writes. Deferred content decisions do not block this prototype. Inventory numeric and symbolic users of proposed vars, flags and trainer IDs, including scripts, generated data, tests and special ranges. Document every proposed allocation and rollback plan first. Never rely on a label alone. No workflow change or ROM publication.

## Suggested reviewable sequence

| Step | Depends on | Deliverable and acceptance | Validation |
| --- | --- | --- | --- |
| 003A • Baseline and state contract | Reviewed head | Record ROM, static RAM, save sizes and trainer counts. Design a versioned unset/selected/received contract, one canonical starter choice and one mode. Map out retired trainer reuse versus a new bitmap. No permanent allocation during investigation. | Reproduce [measurements](CAPACITY.md), back up fixture saves, enumerate references, identify migration limits. |
| 003B • Difficulty | A and validated mode mapping | Explicit mapping of Normal, Difficult, Expert to three non-test party slots. Explain the rules and lock the confirmed choice for the playthrough. Initialise after NewGameInitData. Separate unset from Easy. Handle cancellation and invalid data without silently changing difficulty. | Three fresh starts, cancel, reset, save/reload, invalid and legacy saves. Fixture parties must be distinct. Detect missing party fallback. Verify partner lookup as well. |
| 003C • Partner assignment | A and [locked matrix](LEGENDARY_STARTERS.md) | Single lookup derives player, Ash and Cade. Luca always gets Charmander. Persist once after confirmation. Avoid legacy Hoenn rival assumptions and duplicate gift paths. | Table-test all rows, decline and retry, repeat interaction, reload and full party. Never grant both a PC and party copy. |
| 003D • Level-5 viability | C | Implement only approved opening moves and the required Cosmog progression through level 20. Preserve official stats, Kubfu and Type: Null data. Define a guard against premature final evolution from legacy triggers before exposing progression beyond the demo. | Check Confusion and Teleport, Leer/Rock Smash/Endure, Imprison/Tackle/Aerial Ace. Verify Cosmic Power at 20, cancel and retry evolution, no duplicate prompt or silent move loss. |
| 003E • Integrated fixture | B–D | Exercise one trainer identity with three visibly different parties using disposable test data. Save after partner selection, fight, reload and prove progress persists. Report which inherited scripts still require replacement. | Run the matrix below. Confirm winning sets the correct shared defeat flag and losing allows retry. Measure resource deltas. |
| 003F • Review | E | Provide diff, checks, known failures, remaining risks and short emulator instructions. Record actual slots and migration decisions. | Build, targeted tests, full regression and local emulator smoke test on disposable saves. Stop for review before expansion. |

One proposed mapping for B would use the existing Normal slot for Normal, repurpose Easy for Difficult and Hard for Expert **only if** generator, script and ordering checks show no numeric assumptions. Otherwise introduce explicit mappings in a separately reviewed change. Never shift constants without checking generated tables and partner IDs. Apply the approved lock. Document and verify [enforcement assumptions](DIFFICULTY_SETTINGS.md) before implementing battle restrictions separately. Never add mandatory caps or automatic scaling.

## Failure cases and evidence

- **003A** — Record numeric IDs, aliases, reserved ranges, ownership and reset behaviour. Check reuse against defeat flags, scripts and partners. Use separate fresh, older, unknown, damaged and interrupted-write fixtures. Reject unsupported data before writes. Verify identical source bytes after rejection. Keep backup sectors for recovery and keep critical state out of unverified Block 3.
- **003B–C** — Test cancellation before confirmation, mode lock afterwards and interrupted gift receipt. Explain choices in game. Verify that replaying dialogue cannot grant another partner. Preserve difficulty when the player loses.
- **003D** — Trace level 20 and record the future 40/50 gates, unique item safeguards and delayed attempts. Specify XP sharing on/off and cap test cases before tuning. No global XP or evolution rewrite.
- **003E–F** — Deliberately omit a variant in a disposable negative fixture. Detect silent Normal fallback before accepting generated data. Compare link occupancy, static RAM, representative heap and stack observations and save sizes with baseline. Report any unavailable measurements, failures and rollback instructions. Defer resource pruning.

## Nine required runs

Use [technical matrix](TECHNICAL_REQUIREMENTS.md) for Cosmog, Kubfu and Type: Null independently on all three modes. In each cell verify new game, confirmed choice, derived partners, level and moves, trainer variant, win/loss, reload and duplicate prevention. Test both sides of each state transition on copies. A migration failure blocks release. Keep the prior compatible build and fixtures. Do not write to the owner’s only save.

For manual acceptance in Delta or a supported local emulator, start a disposable game, pick the requested mode and partner, inspect the summary, save, close, reopen and return to the gift point. Check that no second gift appears. Record the opposing roster and retry after defeat. Supply mode-specific expected rosters with the future build.

## Handoff to the opening demonstration

Require a verified startup destination, empty-party-safe rescue sequence, Elowen and companion scripts, early encounter subset, route and return warps, ordinary healing, first disturbance, trainer state and a badge/TM grant before declaring the demo playable. Include Bramblewick field help, all 18 pre-Rowan types, difficulty enforcement, optional cap safety, shiny probability checks and party XP balance. These are incrementally tested **milestone 4** tasks. Defer final scrolls, Core, shrine art, complete roster, all rematches and endgame state. Resolve the first attacker, dialogue, lab placement, Rowan’s early balance and reward recovery before those scenes ship.
