# Gameplay systems

**Approved** ([Specification 01](MASTER_DESIGN.md)) — Use modern official mechanics where the expansion supports them. Include Mega Evolution. Existing Pokémon use official moves only. The unique original Mythical Pokémon alone may receive a custom signature move.

Allow solo evolution for every obtainable Pokémon with an evolution. Balance [legendary starters](LEGENDARY_STARTERS.md) across the adventure and avoid excessive legendary availability. Include side quests, secrets, optional exploration, challenging battles and New Game Plus.

**Approved** — Offer [optional partner evolution](LEGENDARY_STARTERS.md) between Gyms 6 and 7. Explain permanent choices before the player commits. See [Eternyx §§5–8](MYTHICAL_GUARDIAN.md) for the approved ability, move, learnset and compatibility.

**Pending** — Mega acquisition event, individual special evolution triggers and New Game Plus carryover.

## Legendary partner systems — Approved

Follow [Specification 04](LEGENDARY_STARTERS.md) for protected evolution items, level and story requirements, immediate signature moves and Move Reminder access. Preserve Scarlet/Violet TM compatibility for Cosmog’s family and Sword/Shield TM and TR compatibility for Kubfu’s and Type: Null’s families. Balance teaching item availability separately. RKS System and Multi-Attack follow Silvally’s held Memory. All 17 are reusable and interchangeable outside battle.

## Encounters and solo evolution

**Approved direction** — Support all included evolutions without trading or external games. [Regional Pokédex §§18–20](REGIONAL_POKEDEX.md) lists examples and encounter requirements.

**Approved** — Use Linking Cords and suitable evolution items, including Cord alternatives for Shelmet and Karrablast. Make Remoraid obtainable for Mantyke. Validate each special condition individually and protect legendary items.

## New Game Plus — Approved feature

[Post-game §25](POST_GAME.md) requires explicit confirmation before resetting story progress. Explain every loss and retention. Validate save structure, flags and compatibility. Unlocks, carryover, separate save preservation and new campaign setup remain **Pending**. Any exception to starter exclusivity requires separate approval.

---

**Specification 10** · See [difficulty and levels](DIFFICULTY_SETTINGS.md), [guardian design](MYTHICAL_GUARDIAN.md) and [technical validation](TECHNICAL_REQUIREMENTS.md).

## 1. Core gameplay philosophy — APPROVED

Pokémon Eternal Rune should deliver an original, substantial Pokémon adventure that retains the accessibility and charm of the GBA games while incorporating selected modern Pokémon mechanics.

**The game should appeal to**

* Casual Pokémon players.
* Experienced Pokémon players.
* Competitive-minded players.
* Nuzlocke players.
* Monotype challenge players.
* Players who enjoy exploration.
* Players who enjoy collecting Pokémon.
* Players seeking substantial post-game content.

Difficulty should primarily arise from meaningful decisions, intelligent opponents and interesting team compositions rather than excessive grinding.

The game should respect the player’s time.

Quality-of-life improvements should reduce unnecessary frustration without removing meaningful gameplay challenges.

## 7. Modern Pokémon mechanics — APPROVED DIRECTION

Where supported and appropriate, Eternal Rune should incorporate modern official Pokémon mechanics.

**These may include**

* Physical and special move categories.
* Fairy typing.
* Modern official Pokémon abilities.
* Modern official held items.
* Modern move effects.
* Modern type interactions.
* Regional Pokémon forms.
* Modern evolutionary families.
* Weather mechanics.
* Terrain mechanics.
* Entry hazards.
* Ability interactions.
* Updated battle AI.

Preserve official Pokémon identities and established mechanics.

Where official mechanics differ between generations, establish and document a consistent ruleset.

Do not arbitrarily combine incompatible generation-specific mechanics.

Validate the installed pokeemerald-expansion configuration before making implementation assumptions.

## 8. Mega Evolution — APPROVED

Unlock player Mega Evolution between Gyms 5 and 6. Verify engine configuration before use.

Champion Finn’s Mega Absol is a significant intended application of this mechanic.

Mega Evolution should remain a meaningful strategic mechanic rather than an unrestricted permanent transformation.

Preserve official Mega Evolution species, abilities and statistical changes.

**Pending decisions include**

* Exact acquisition event within the approved window between Gyms 5 and 6.
* Key Stone acquisition.
* Mega Stone distribution.
* Available Mega Evolution species.
* Trainer usage.
* Difficulty-specific availability.
* Post-game Mega Stone acquisition.

Do not automatically make every Mega Stone available early in the adventure.

Do not introduce custom Mega Evolutions without owner approval.

## 9. Other major battle mechanics

Mega Evolution is the currently selected major additional battle transformation mechanic.

**The following mechanics have not been approved for inclusion**

* Dynamax.
* Gigantamax.
* Terastallization.
* Z-Moves.

Do not enable these systems merely because they may be supported by the repository.

**Additional mechanics must be evaluated against**

* Gameplay balance.
* GBA interface limitations.
* Development complexity.
* Battle AI support.
* The intended identity of Eternal Rune.

## 10. Official Pokémon data policy — APPROVED

Existing Pokémon should retain their official identities.

**Preserve official**

* Base stats.
* Typing.
* Abilities.
* Species characteristics.
* Appropriate moves.
* Established evolutionary forms.

Selected evolution requirements may be adapted to suit Eternal Rune’s single-player progression.

The legendary starter families have specifically documented progression requirements and learnsets.

Do not overwrite these approved configurations with unrelated default data.

Do not invent custom moves for existing Pokémon.

Eternyx alone learns Eternal Rune through normal progression at level 77. Preserve Move Reminder access and standard copying rules. This special Ghost attack has 100 power, 100% accuracy, 5 PP and a 30% chance to lower Special Defense by one stage. Filter reduces standard 2× weaknesses to 1.5×. Preserve Recover at level 63. See [authoritative mechanics](MYTHICAL_GUARDIAN.md).

## 12. Experience Share and training

**Approved** — Party-wide Experience Share with an on/off setting. Verify XP distribution to participants and reserves, persistence, starter balance, progression and optional cap interactions on every difficulty.

**Additional training proposals**
* Accessible Trainer rematches.
* Appropriate experience rewards.
* Late-game training opportunities.
* Post-game EV training facilities.

The exact Experience Share implementation remains pending.

**Evaluate its effect on**

* Difficulty progression.
* Optional exploration.
* Overlevelling.
* Nuzlocke challenges.
* Legendary starter evolution timing.
* Post-game progression.

Avoid forcing players to repeatedly defeat ordinary wild Pokémon solely to remain appropriately levelled.

## 13. Pokémon management quality-of-life features — PROPOSED

**Evaluate support for**

* Accessible Move Reminder services.
* Convenient Move Deleter services where necessary.
* Reusable TMs.
* Improved Pokémon storage interfaces.
* Accessible nature modification.
* EV training assistance.
* EV reset methods.
* IV improvement methods.
* Ability Capsules.
* Ability Patches.
* Improved friendship information.
* Improved Pokémon summary information.
* Convenient held-item management.

These are candidate quality-of-life features rather than a requirement to implement every feature immediately.

Determine appropriate availability timing.

Avoid providing unrestricted competitive optimisation tools too early if they undermine progression.

Preserve meaningful team-building decisions.

## 14. Evolution accessibility — APPROVED DIRECTION

Players should be able to obtain supported evolutionary forms through single-player gameplay.

**The game must not require**

* External Pokémon games.
* Multiplayer trading.
* External hardware.
* Online services.

Use the Linking Cord and appropriate evolution-item alternatives where suitable.

Provide accessible solutions for unusual evolution requirements.

Preserve meaningful friendship, time-of-day and location-based evolution mechanics where appropriate.

Unique legendary starter evolution requirements remain governed by LEGENDARY_STARTERS.md.

Evolution items required for ordinary Pokémon should not be permanently missable.

## 15. HM-free traversal — APPROVED

Require all three conditions for each use. The player has the HM or equivalent unlock, has the required Badge or story permission, and carries at least one compatible Pokémon. Compatibility alone suffices for the party check. Teaching the move for battle remains optional.

On interacting with an obstacle, automatically offer the action and name the compatible Pokémon. Check the same gates for relevant menu actions, including destination restrictions. Explain the specific missing unlock, permission or party compatibility. Test each missing condition, cancellation, party changes, return paths and premature shortcuts.

Introduce the system through a Bramblewick NPC. Repeat the explanation in context at the first unlock and give short reminders at later unlocks. Provide a repeatable explanation later in the adventure. Example text for GBA window testing follows.

> Once you have Cut and the right Badge, a partner that can learn Cut can clear trees. You can keep all four battle moves!

> Aron can use Rock Smash here. Break the rock?


**Potential traversal capabilities include**

* Cutting obstacles.
* Crossing water.
* Moving rocks.
* Breaking rocks.
* Climbing terrain.
* Underwater exploration.
* Fast travel.

Exact abilities, compatible parties and permission gates require route review.

Traversal requirements must be integrated into the regional route graph.

Avoid forcing players to retain an otherwise unwanted Pokémon solely to access essential locations.

Do not implement traversal mechanics before their progression requirements are established.

## 16. Fast travel and exploration convenience

The player should eventually gain convenient access to previously explored settlements.

**Potential systems include**

* Fly.
* Badge-based fast travel.
* Transport services.
* Unlockable shortcuts.

The exact implementation remains pending.

Fast travel should not allow players to bypass mandatory story progression.

Previously inaccessible locations should remain appropriately gated.

The Hollow may require its own internal travel or shortcut system.

## 17. Wild encounter systems

Preserve the encounter design principles established in REGIONAL_POKEDEX.md.

**Evaluate supported systems for**

* Grass encounters.
* Cave encounters.
* Fishing.
* Surfing.
* Underwater encounters.
* Static encounters.
* Rare encounters.
* Time-of-day encounters.
* Environmental encounter variation.
* Progression-dependent encounters.

Encounter rates should support exploration without making ordinary travel excessively frustrating.

Do not implement the complete candidate Pokédex until roster reconciliation is complete.

Avoid using excluded evolutionary families as placeholder encounters in final Eternal Rune maps.

## 18. Shiny Pokémon

Ordinary shiny Pokémon should remain rare and exciting.

**Approved** — Base shiny probability of 1 in 2,048. Verify the effective unmodified probability in encounter generation and test each modifier separately and together. Preserve shiny eligibility for Eternyx.

**Evaluate**

* Shiny Charm availability.
* Optional shiny hunting methods.
* Static encounter shiny eligibility.
* Legendary shiny eligibility.
* New Game Plus interactions.

Luca’s shiny Phantump storyline is a separate narrative feature.

Do not establish its outcome or capture ownership without the relevant story decision.

## 19. Nuzlocke accessibility — APPROVED DIRECTION

Eternal Rune should support players attempting Nuzlocke challenges.

**Relevant design principles include**

* Diverse early encounters.
* Distinct encounter locations.
* Reasonable access to different Pokémon types.
* Meaningful Trainer difficulty.
* Clear progression.
* Avoidance of unnecessary unavoidable losses.
* Accessible information concerning important battle challenges.

A dedicated automated Nuzlocke mode has not yet been approved.

**Potential automated features may include**

* First-encounter tracking.
* Fainted Pokémon restrictions.
* Mandatory nicknames.
* Tracking compliance with voluntarily selected caps.
* Encounter area tracking.
* Challenge completion records.

These remain proposals.

The game should remain suitable for manually enforced Nuzlocke rules even if an automated mode is not implemented.

## 20. Monotype accessibility — APPROVED DIRECTION

The owner wants players to have meaningful opportunities to complete monotype challenges.

The regional roster should provide broad early-game type diversity.

All 18 types must be obtainable before Rowan, counting current types only.

Do not sacrifice game balance or environmental consistency solely to satisfy this objective.

Evaluate whether each type has sufficient evolutionary families to support a meaningful full-game challenge.

A dedicated automated monotype mode remains optional and unapproved.

## 21. Optional quests and rewards

The region should contain optional activities beyond the main Gym progression.

**Potential quest categories include**

* Pokémon research.
* Environmental conservation.
* Historical investigations.
* Ancient artefact discoveries.
* Rare Pokémon encounters.
* Fossil restoration.
* Optional Trainer challenges.
* Evolution item acquisition.
* Companion character encounters.

Quests should provide meaningful rewards or narrative development.

Avoid excessive repetitive collection tasks.

A dedicated quest log may be considered if technically practical.

The exact quest tracking interface remains pending.

## 22. Player customisation — PENDING

**Potential cosmetic features include**

* Alternative player appearances.
* Clothing.
* Hats.
* Special post-game rewards.

The secret level-100 opponent may reward a distinctive cap.

Wearable cosmetic support has not been confirmed.

Do not establish a large customisation system as a mandatory development dependency.

If full cosmetic customisation is impractical, propose a suitable alternative for the reward.

## 23. New Game Plus — APPROVED FEATURE

New Game Plus remains an approved post-game feature.

Its detailed requirements are recorded in POST_GAME.md.

**The final system must establish**

* Unlock conditions.
* Carryover rules.
* Story reset behaviour.
* Difficulty selection.
* Legendary starter exclusivity.
* Save protection.
* Replay incentives.

Do not implement New Game Plus until the underlying save and progression systems are stable.

Do not risk existing player save data through an inadequately tested reset system.

## 24. Accessibility and player communication

**Approved** — Explain custom systems in game with concise contextual prompts and repeatable help. Avoid repeated interruptions. Cover Linking Cords and other solo alternatives, protected progression items, optional level caps, Experience Share, Mega Evolution and the Echo Trial. Explain permanent consequences before asking for confirmation.

**Particular attention should be given to**

* Difficulty selection.
* Legendary starter selection.
* Permanent evolution choices.
* Alternate-form conversion.
* Unusual evolution requirements.
* Traversal abilities.
* New Game Plus.
* Irreversible decisions.

Avoid requiring players to consult external guides to understand essential progression.

NPC dialogue, item descriptions and relevant interfaces should communicate important information.

Provide confirmation before significant irreversible choices.

Unique progression items must not be accidentally lost, sold or permanently missed.
