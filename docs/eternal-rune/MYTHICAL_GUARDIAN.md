# Eternyx — The Eternal Guardian Pokémon

**Specification 11** is the authoritative design for Eternyx and The Hollow’s final chapter. Section 19 distinguishes approved decisions from implementation proposals. No engine capability, permanent identifier or finished asset is implied.

| Scope | Status |
| --- | --- |
| Species, Runic Sentinel, stats, Filter, Eternal Rune, learnset, compatibility and Pokédex entry | Approved. The six base stats are locked. |
| Guardian sacrifice and the player’s restoration of The Hollow | Approved narrative outcome. Capture is optional. |
| Battle builds | Examples only |
| Encounter levels, two phases, sanctuary name and precise placement, second credits | Proposed implementation targets |
| Assets, engine support, persistence and tests | Pending validation |

See [story](STORY.md), [post-game progression](POST_GAME.md), [Pokédex](REGIONAL_POKEDEX.md), [gameplay](GAMEPLAY_SYSTEMS.md) and [consolidation notes](DESIGN_DECISIONS.md).

## 2. Species identity

| Attribute | Specification |
| --- | --- |
| Name | Eternyx |
| Classification | Eternal Guardian Pokémon |
| Species category | Original mythical Pokémon |
| Primary type | Dragon |
| Secondary type | Ghost |
| Height | 4.2 m |
| Weight | 480 kg |
| Gender | Genderless |
| Ability | Filter |
| Hidden ability | None |
| Catch rate | 3 |
| Egg group | Undiscovered |
| Experience growth | Slow |
| Evolution | None |
| Alternate forms | None |
| Shiny variant | Yes |

Eternyx is the original mythical Pokémon created specifically for Pokémon Eternal Rune.

It must be a unique, exceptionally powerful Pokémon with significant narrative importance.

It is not a starter Pokémon and must not be obtainable before completing the main Pokémon League storyline and progressing through The Hollow.

Only one Eternyx may be obtained through its intended encounter per playthrough.

## 3. Visual design

The approved visual direction is called the Runic Sentinel.

Eternyx must resemble a conventional legendary Pokémon rather than an overly realistic fantasy dragon.

**Core design characteristics**

* Majestic quadrupedal dragon.
* Smooth, streamlined black obsidian armour.
* Distinctive crown-like horns or crest.
* Large spectral wings.
* Prominent circular ancient runes across its chest and shoulders.
* Subtle glowing fractures throughout its armour.
* Curved tail terminating in spectral energy.
* Powerful but noble and protective appearance.
* Clean, recognisable silhouette suitable for GBA pixel art.

Avoid excessive spikes, overly complicated armour, unnecessary visual clutter and photorealistic proportions.

### Normal palette

* Black and charcoal obsidian armour.
* Spectral violet energy.
* Luminous purple runes.
* Violet spectral wings and tail energy.
* Pale violet glowing eyes.

### Shiny palette

* Retain the dark obsidian armour.
* Replace violet spectral energy with luminous eternal gold.
* Golden runes, wings, eyes and tail energy.
* Preserve the normal variant’s silhouette and physical design.

Normal and shiny Eternyx are colour variants of the same species. They are not separate battle forms and must have identical stats, abilities and mechanics.

## 4. Base stats

The following base stats are approved and locked.

| Stat | Value |
| --- | --- |
| HP | 110 |
| Attack | 100 |
| Defense | 125 |
| Special Attack | 140 |
| Special Defense | 125 |
| Speed | 80 |
| Total | 680 |

**Battle identity**

* Bulky special attacker.
* Exceptional defensive capabilities.
* Powerful Ghost and Dragon special attacks.
* Reliable recovery.
* Capable of defensive and offensive setup.
* Moderate Speed provides a meaningful competitive weakness.

Eternyx should be comparable in overall power to major legendary Pokémon such as Giratina, Solgaleo and Lunala.

Do not reduce its approved base stats solely because it is stronger than ordinary Pokémon.

## 5. Ability

Eternyx’s sole ability is Filter.

Use the existing official Pokémon ability and its established mechanics.

Filter reduces damage received from super-effective attacks by 25%.

**Eternyx’s natural Dragon/Ghost weaknesses are**

* Ice.
* Ghost.
* Dragon.
* Dark.
* Fairy.

Under standard conditions, Filter reduces the damage multiplier for these weaknesses from 2× to 1.5×.

Filter represents Eternyx’s protective obsidian armour and ancient spiritual energy.

Do not create a custom ability.

## 6. Exclusive signature move

Eternyx possesses the only completely original move approved for Pokémon Eternal Rune.

### Eternal Rune

| Attribute | Specification |
| --- | --- |
| Move name | Eternal Rune |
| Type | Ghost |
| Category | Special |
| Base power | 100 |
| Accuracy | 100% |
| Base PP | 5 |
| Priority | 0 |
| Makes contact | No |
| Target | One selected opposing Pokémon |
| Secondary effect | 30% chance to lower the target’s Special Defense by one stage |

**Move description**

“The user unleashes ancient runic energy upon the target. This may also lower the target’s Sp. Def.”

The final displayed description may be shortened if necessary to fit the GBA interface, without changing its meaning.

### Mechanical requirements

* Use established battle engine mechanics wherever possible.
* Apply standard same-type attack bonus.
* Respect type immunities and ordinary battle rules.
* Respect Protect and applicable ability, item and secondary-effect interactions.
* Do not grant guaranteed Special Defense reduction.
* Do not bypass abilities unless required by existing standard mechanics.
* Do not add additional effects beyond those specified.

Eternal Rune must not be distributed to other species through their ordinary learnsets, TMs or move tutors.

Standard move-copying mechanics may continue to operate according to the game’s established battle rules.

### Animation concept

Ancient glowing runes form a circular seal around the target.

The seal intensifies before releasing a concentrated burst of spectral energy.

Use violet spectral effects as the primary visual identity.

A separate golden animation for shiny Eternyx is not required. It may be considered later if technically straightforward and affordable within the graphics budget.

Prioritise a polished GBA-compatible animation using existing animation systems and reusable effects where appropriate.

## 7. Level-up learnset

The following learnset is approved.

| Level | Move |
| --- | --- |
| 1 | Astonish |
| 1 | Twister |
| 1 | Protect |
| 1 | Confuse Ray |
| 7 | Dragon Breath |
| 14 | Hex |
| 21 | Ancient Power |
| 28 | Will-O-Wisp |
| 35 | Dragon Pulse |
| 42 | Shadow Ball |
| 49 | Cosmic Power |
| 56 | Aura Sphere |
| 63 | Recover |
| 70 | Calm Mind |
| 77 | Eternal Rune |
| 84 | Phantom Force |
| 91 | Destiny Bond |
| 98 | Draco Meteor |

Use the existing expansion move identifiers corresponding to these official moves.

The seven-level progression is intentional and reflects the learnset structure of major legendary Pokémon.

Eternyx must have appropriate access to its previous level-up moves through the game’s move reminder system.

Eternal Rune must remain recoverable through the move reminder if forgotten.

Recover is an intentional component of Eternyx’s battle identity and must not be removed without approval.

## 8. TM compatibility

The approved compatibility design includes the following moves.

### Ghost

* Shadow Ball
* Hex
* Phantom Force

### Dragon

* Dragon Pulse
* Dragon Claw
* Draco Meteor
* Dragon Tail

### Fire

* Flamethrower
* Fire Blast
* Will-O-Wisp

### Electric

* Thunderbolt
* Thunder

### Psychic

* Psychic
* Psyshock
* Calm Mind

### Fighting

* Aura Sphere
* Focus Blast
* Body Press

### Steel

* Flash Cannon
* Iron Head

### Rock

* Power Gem
* Rock Slide

### Dark

* Dark Pulse
* Snarl

### Defensive and utility

* Protect
* Substitute
* Reflect
* Light Screen
* Rest
* Sleep Talk

### General offensive

* Hyper Beam
* Giga Impact
* Earthquake

This is the approved foundation for Eternyx’s move compatibility.

Validate against the final Eternal Rune TM and tutor register before implementation.

Moves that are not available as TMs in the final game may be provided through an appropriate existing tutor or level-up mechanism where already specified.

Do not create additional custom moves.

Any significant additions or removals must be documented and reviewed.

## 9. Intended battle builds

These examples demonstrate Eternyx’s intended versatility and are not mandatory NPC encounter movesets.

### Eternal Guardian

* Eternal Rune
* Dragon Pulse
* Calm Mind
* Recover

Suggested item: Leftovers.

Suggested nature: Modest.

### Ancient Fortress

* Eternal Rune
* Will-O-Wisp
* Cosmic Power
* Recover

Suggested item: Leftovers.

Suggested nature: Bold.

### Runic Devastation

* Eternal Rune
* Draco Meteor
* Aura Sphere
* Flamethrower

Suggested item: Choice Specs.

Suggested nature: Modest.

Eternyx’s combination of Filter, recovery and defensive setup is intentionally powerful.

Its availability as a late post-game reward is an important part of its overall balance.

## 10. Pokédex entry

**Approved narrative entry**

“When an ancient civilisation threatened the balance of Aevora, Eternyx sacrificed its physical form to protect the world beneath. The glowing runes across its fractured armour are said to contain the power of an eternal seal.”

Preserve this meaning when adapting the entry to the final Pokédex text limits.

## 11. Ancient history and narrative significance

Eternyx is the ancient guardian responsible for protecting The Hollow.

Long before the events of the game, an advanced civilisation discovered an extraordinary source of Ancient Power beneath Aevora.

The civilisation attempted to extract and exploit this energy beyond sustainable limits.

Its actions destabilised the natural balance of the region and caused a catastrophic collapse.

Eternyx intervened.

To prevent the destruction of the world beneath Aevora, Eternyx sacrificed its physical form and channelled its power into an ancient protective barrier.

This barrier preserved The Hollow and its ecosystems for centuries.

The glowing runes across Eternyx’s armour represent its connection to this ancient protective seal.

The Aether Foundation’s activities during the main storyline disturb the same source of Ancient Power.

The player and their legendary starter partner prevent an immediate regional catastrophe during the main storyline.

However, the damage caused by these events leaves the ancient barrier weakened.

This establishes the central conflict of The Hollow’s post-game storyline.

Do not undermine the player’s achievements during the main storyline. The player successfully prevents the immediate catastrophe, but a deeper ancient problem remains unresolved.

## 12. The Hollow’s final storyline

Eternyx must be the culmination of The Hollow’s storyline.

It must not be treated as an unrelated optional legendary encounter.

The player must remain the central hero responsible for saving The Hollow.

Structure the storyline around the following six stages.

### Stage 1 — A World Beneath

After becoming Champion, the player gains access to The Hollow.

The player discovers extraordinary underground ecosystems, ancient structures and Pokémon populations previously unknown to much of modern Aevora.

Signs of environmental instability gradually become apparent.

### Stage 2 — The Forgotten Guardian

Exploration of The Hollow reveals ancient inscriptions, historical records and damaged structures.

**These discoveries gradually explain**

* The ancient civilisation.
* Its exploitation of Ancient Power.
* The original catastrophe.
* Eternyx’s sacrifice.
* The purpose of the protective barrier.

Cade contributes his research and historical knowledge.

The player remains responsible for exploration, discoveries and progression.

### Stage 3 — The Failing Seal

The player discovers that the events of the main storyline weakened the protective barrier.

The Hollow’s ecosystems are becoming increasingly unstable.

The player learns that restoring the ancient protective system is necessary to prevent another catastrophe.

### Stage 4 — Restoration of the Runes

The player travels throughout The Hollow, restoring ancient seals and stabilising its environments.

**Integrate this progression with the established Hollow environments**

* Verdant Depths.
* Stillwater Basin.
* Emberheart.
* Frostveil.
* Lost City.
* Deep Ruins.

The restoration process should include meaningful exploration, battles, environmental puzzles and narrative discoveries.

Avoid repetitive fetch quests or unnecessarily tedious backtracking.

Ash, Cade and Luca contribute through their individual strengths and independent activities.

Cade assists with historical interpretation.

Ash contributes through his battling abilities.

Luca contributes through his compassion and intuitive understanding of Pokémon.

Luca must not possess supernatural powers.

The player remains the primary hero and completes the decisive restoration objectives.

### Stage 5 — The Awakening

After completing the required restoration objectives, the player gains access to Eternyx’s sanctuary.

Proposed location name: Sanctuary of Eternity.

The sanctuary is located within the deepest ancient structures beneath the Lost City, with its precise map connection to be determined during Hollow map design.

For the first time in centuries, Eternyx regains its physical form.

Eternyx recognises the player’s actions but challenges them to demonstrate their strength and worthiness.

This begins the final guardian trial.

### Stage 6 — The Eternal Rune

Following the guardian trial, the player completes the restoration of the ancient protective system.

The Hollow becomes stable and capable of sustaining itself without requiring Eternyx’s continuous sacrifice.

Eternyx is freed from its centuries-long obligation.

The player is then given the opportunity to capture Eternyx.

This is the true narrative conclusion of Pokémon Eternal Rune.

## 13. Final encounter design — Proposed implementation

Use the following encounter design as the intended implementation target, subject to technical validation.

| Difficulty | Eternyx encounter level |
| --- | --- |
| Normal | 85 |
| Difficult | 90 |
| Expert | 95 |

**Encounter moveset**

* Eternal Rune
* Dragon Pulse
* Calm Mind
* Recover

Ability: Filter.

Held item: None.

Catch rate: 3.

The encounter must use the game’s established difficulty rules wherever applicable.

Do not introduce artificial stat inflation beyond Eternyx’s approved base stats without further approval.

### Phase 1 — Trial of the Guardian

The player battles Eternyx in a dedicated guardian trial.

The objective is to defeat Eternyx.

Capture must not be possible during this phase.

The battle must feel like a significant final challenge appropriate for a player who has already become Champion and explored The Hollow.

If the player loses, provide a safe and repeatable method of attempting the trial again.

Do not permanently consume essential progression items or invalidate completed restoration objectives.

### Phase 2 — The Guardian’s Choice

After successfully completing the guardian trial and the final restoration sequence, Eternyx willingly presents itself to the player.

A separate traditional capture encounter becomes available.

**The capture encounter must**

* Allow ordinary Poké Ball selection.
* Use Eternyx’s approved catch rate.
* Allow a legitimate shiny encounter.
* Prevent duplicate captures.
* Remain accessible if the player accidentally defeats Eternyx.
* Remain accessible if the player flees or runs out of Poké Balls.
* Not require the entire guardian trial or restoration storyline to be repeated.

Use persistent progression flags to distinguish the completed trial, completed restoration, available capture encounter and successful capture.

Validate the interaction of these flags with saving, resetting, losing battles, leaving maps and returning later.

The exact shiny generation and encounter persistence rules must be documented before implementation.

Do not introduce a shiny lock for Eternyx.

### Narrative independence of capture

Saving The Hollow must not depend on the player successfully capturing Eternyx.

The restoration of The Hollow is the player’s narrative achievement.

Capturing Eternyx is the opportunity and reward that follows.

The player must be able to complete the storyline even if they choose not to capture Eternyx immediately.

## 14. True ending and second credits sequence — Proposed implementation

Completing The Hollow’s restoration should trigger a second ending sequence.

The first credits sequence remains associated with defeating Champion Finn and completing the Pokémon League.

The second ending represents the completion of the game’s overarching ancient guardian storyline.

**Include scenes representing**

* The restored ecosystems of The Hollow.
* Pokémon returning to their natural habitats.
* Professor Elowen documenting the discovery.
* Cade uncovering the history of the ancient civilisation.
* Ash continuing his independent pursuit of becoming an exceptional trainer.
* Luca and Charmander exploring the restored environment.
* Finn acknowledging the player’s achievements.
* Eternyx overlooking the peaceful Hollow.

The player must receive appropriate recognition as the central hero.

Adapt the ending sequence to account for whether Eternyx has already been captured.

Do not create contradictory scenes implying Eternyx remains permanently bound to the sanctuary.

Following the ending, return the player to free exploration.

The game must not become permanently inaccessible after the credits.

## 15. Remaining post-game content

Completing Eternyx’s storyline does not require completing every optional activity.

**The player may continue pursuing**

* Regional Pokédex completion.
* Hollow Pokédex completion.
* Remaining optional legendary encounters.
* Side quests.
* Gym Leader rematches.
* Elite Four and Champion rematches.
* The secret level-100 boss.
* The Echo Trial, subject to its final progression requirements.
* Shiny hunting.
* Other approved optional content.
* New Game Plus.

Eternyx is the final narrative milestone, not necessarily the final optional battle or completion objective.

The secret level-100 boss remains a separate optional end-game challenge.

Do not automatically begin New Game Plus after completing The Hollow.

New Game Plus must remain an intentional player choice with appropriate save protection.

## 16. Graphics and asset requirements

**Future asset register** — Text is approved in §§6 and 10, with display fitting pending. Artwork, audio and effects await production and validation.

**Required or potentially required assets include**

* [ ] Front battle sprite.
* [ ] Back battle sprite.
* [ ] Normal colour palette.
* [ ] Shiny colour palette.
* [ ] Party and Pokédex icon.
* [ ] Overworld encounter sprite.
* [ ] Species cry.
* [ ] Eternal Rune battle animation.
* [ ] Eternal Rune move description.
* [ ] Pokédex entry.
* [ ] Sanctuary map assets.
* [ ] Ancient rune and seal effects.
* [ ] Awakening and restoration cutscene assets.

Validate exact sprite dimensions, palette restrictions, animation requirements, compression formats and asset integration procedures against the installed expansion version.

The approved Runic Sentinel visual direction must remain authoritative.

Create original artwork appropriate for the GBA aesthetic.

Do not copy assets from other ROM hacks or use unlicensed third-party artwork.

Do not assume that concept artwork is directly usable as an in-game sprite.

Final sprites must be individually prepared and tested for readability, palette compliance and correct in-game rendering.

## 17. Technical validation requirements

**During the future implementation planning phase, investigate**

* [ ] Available custom species capacity.
* [ ] Available custom move capacity.
* [ ] Species and move identifier allocation.
* [ ] Pokédex registration.
* [ ] Base stat and ability configuration.
* [ ] Level-up learnset integration.
* [ ] TM and tutor compatibility.
* [ ] Move reminder integration.
* [ ] Normal and shiny palette support.
* [ ] Sprite and icon integration.
* [ ] Custom cry support.
* [ ] Battle animation resource requirements.
* [ ] Dedicated non-capturable guardian trial support.
* [ ] Repeatable capture encounter support.
* [ ] Persistent event flag availability.
* [ ] Save and reset safety.
* [ ] Difficulty-dependent encounter levels.
* [ ] Second ending and credits sequence support.
* [ ] Compatibility with New Game Plus.
* [ ] ROM, graphics and save-data capacity implications.

Do not claim that a feature is supported until the installed expansion configuration has been inspected.

If a proposed encounter mechanic is unsupported, identify the limitation and propose the closest reliable alternative that preserves the narrative and player experience.

Do not silently remove or replace approved features.

## 18. Future testing requirements

**Prepare an implementation test checklist covering**

* [ ] Correct species name, typing, stats and ability.
* [ ] Correct normal and shiny palettes.
* [ ] Correct Eternal Rune power, accuracy, PP and secondary effect.
* [ ] Filter damage reduction.
* [ ] Correct type immunities.
* [ ] Correct level-up learnset.
* [ ] Correct move reminder access.
* [ ] Correct TM and tutor compatibility.
* [ ] Guardian trial availability only after required progression.
* [ ] Correct encounter level on all three difficulties.
* [ ] Guardian trial victory and defeat.
* [ ] Prevention of capture during the trial.
* [ ] Successful restoration sequence.
* [ ] Capture encounter availability.
* [ ] Accidental knockout recovery.
* [ ] Fleeing and returning.
* [ ] Saving and resetting at each encounter stage.
* [ ] Prevention of duplicate Eternyx captures.
* [ ] Shiny encounter eligibility.
* [ ] Ending sequence with Eternyx captured.
* [ ] Ending sequence with Eternyx not captured.
* [ ] Continued free exploration after the ending.
* [ ] New Game Plus compatibility.
* [ ] No permanent progression blockers.

Include regression testing for all three legendary starter choices and all three difficulty settings.

## 19. Design status and remaining decisions

**The following are approved**

* Eternyx’s name.
* Dragon/Ghost typing.
* Runic Sentinel visual direction.
* Violet normal palette.
* Gold shiny palette.
* Base stats totalling 680.
* Filter ability.
* Eternal Rune signature move and mechanics.
* Level-up learnset.
* TM compatibility foundation.
* Physical characteristics.
* Pokédex identity.
* Recover access.
* Role as the ancient guardian.
* Role as the final narrative milestone in saving The Hollow.

**The following are the intended design proposals for the final encounter and require implementation validation**

* Sanctuary of Eternity location name.
* Exact sanctuary map placement.
* Difficulty-dependent encounter levels of 85, 90 and 95.
* Two-stage guardian trial and capture sequence.
* Second credits sequence.
* Exact restoration objectives and puzzle designs.
* Exact cutscene scripts.
* Shiny encounter persistence rules.
* Detailed event flag architecture.
* Final graphics and audio assets.

Preserve the approved creative direction while clearly distinguishing implementation proposals from verified engine capabilities.
