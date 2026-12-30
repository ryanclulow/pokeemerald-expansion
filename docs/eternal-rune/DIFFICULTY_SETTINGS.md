# Difficulty settings

**Approved** ([Specification 01](MASTER_DESIGN.md)) — Offer three settings. Increasing opponent levels alone is insufficient.

| Setting | Battle design |
| --- | --- |
| Normal | Accessible, enjoyable traditional Pokémon adventure. |
| Difficult | A meaningful increase in tactical challenge. |
| Expert | Strategically coordinated teams, appropriate held items, competitive movesets, coverage, abilities and intelligent battle behaviour. Opponents may use fully evolved Pokémon earlier than usual. |

## Specification 05 — Gym battles

Three difficulty settings:

* Normal
* Difficult
* Expert

### Normal

An accessible but engaging traditional Pokémon experience.

Gym Leaders should have sensible movesets, appropriate coverage and manageable strategies.

The player should not require competitive Pokémon knowledge to complete the adventure.

### Difficult

A meaningful increase in tactical challenge.

Use improved movesets, stronger coverage, appropriate held items and more intelligent battle behaviour.

The proposed baseline uses the same Gym species as Normal with each Pokémon one level higher.

The increased challenge must come from more than level differences.

### Expert

A strategically demanding Pokémon experience.

Gym Leaders should utilise coordinated teams featuring:

* Weather.
* Terrain.
* Entry hazards.
* Speed control.
* Status conditions.
* Defensive synergy.
* Offensive coverage.
* Held items.
* Appropriate abilities.
* Setup strategies.
* Intelligent switching where supported.

Fully evolved Pokémon may appear earlier than their normal evolution levels in opposing Trainer teams.

Expert Gym teams generally contain five or six Pokémon.

Expert ace levels are two levels higher than the Normal equivalents.

The detailed [Expert Gym sets](GYM_LEADERS.md) are the working battle specifications. Validate legality, engine compatibility and balance before implementation.

The project owner has delegated detailed moveset, ability and held-item design to the assistant.

Normal and Difficult movesets and held items still require detailed design. Do not automatically classify upstream default movesets as the final approved designs.

**Pending** — Exact difficulty selection interface, level caps, EVs, IVs, player item restrictions, AI configuration and difficulty-changing rules remain pending.

### Intended ace levels

| Gym | Normal ace | Difficult ace | Expert ace |
| --- | --- | --- | --- |
| Rowan | 14 | 15 | 16 |
| Brockett | 22 | 23 | 24 |
| Tessa | 29 | 30 | 31 |
| Marin | 36 | 37 | 38 |
| Ember | 43 | 44 | 45 |
| Astrid | 49 | 50 | 51 |
| Morrigan | 57 | 58 | 59 |
| Draven | 65 | 66 | 67 |

These levels describe opponents. Player caps, obedience, experience scaling and prize money remain **Pending**. See [Gym Leaders](GYM_LEADERS.md) for sets and validation requirements.

## 12. League difficulty progression

| Trainer | Normal ace | Difficult ace | Expert ace |
| --- | --- | --- | --- |
| Draven | 65 | 66 | 67 |
| Darius | 69 | 70 | 71 |
| Selene | 71 | 72 | 73 |
| Magnus | 73 | 74 | 75 |
| Nyra | 75 | 76 | 77 |
| Finn | 78 | 79 | 80 |

The intended main-game conclusion occurs at approximately levels 78–80.

This leaves substantial room for post-game progression towards level 100.

These are opponent progression targets, not automatically enforced player level caps.

## 13. Proposed League rules — PENDING FINAL APPROVAL

| Feature | Normal | Difficult | Expert |
| --- | --- | --- | --- |
| Elite Four team size | 5 | 5 | 6 |
| Champion team size | 6 | 6 | 6 |
| Battle style | Switch | Set | Set |
| Held items | Selective | Strategic | Competitive |
| AI | Standard | Advanced | Highest supported |
| Player bag items during battle | Allowed | Restricted | Disabled |
| Battle order | Fixed | Fixed | Fixed |
| Legendary opponents | None | None | None |

**Pending** — The precise Difficult-mode bag restrictions remain undecided.

Specification 10 leaves these restrictions open. Obtain owner approval before enforcing them.

See [Elite Four](ELITE_FOUR.md) and [Champion Finn](CHAMPION.md).

---

**Specification 10** · The following sections cover the whole game. Earlier Gym and League tables describe specific encounters. Proposed restrictions await approval. See the [test matrix](TECHNICAL_REQUIREMENTS.md).

## 2. Difficulty selection — APPROVED

**The game will feature three difficulty settings**

* Normal.
* Difficult.
* Expert.

The selected difficulty must meaningfully influence important Trainer battles.

### Normal

Intended for players seeking an accessible but engaging Pokémon adventure.

**Design principles**

* Reasonable opponent team sizes.
* Balanced movesets.
* Accessible progression.
* Forgiving battle rules.
* Moderate strategic complexity.
* Opportunities to recover from mistakes.

Normal should not be excessively easy or require little thought.

### Difficult

Intended for experienced Pokémon players seeking a more demanding adventure.

**Design principles**

* Improved opponent movesets.
* More strategic held items.
* Improved battle AI.
* Greater tactical complexity.
* Modestly increased opponent levels.
* More demanding team-building decisions.

Difficult should provide a meaningful increase in challenge without requiring competitive-level optimisation throughout the entire adventure.

### Expert

Intended for highly experienced players seeking a substantial strategic challenge.

**Design principles**

* Coordinated opponent teams.
* Competitive movesets.
* Strategic held items.
* Appropriate abilities.
* Strong battle AI.
* Weather and terrain strategies.
* Entry hazards.
* Defensive and offensive synergy.
* Setup opportunities.
* Priority moves.
* Intelligent switching where supported.
* Meaningful coverage against opposing types.

Expert Gym Leaders may use fully evolved Pokémon earlier than would normally occur in wild encounters or ordinary player progression.

Expert difficulty must not rely solely on inflated opponent levels.

## 3. Difficulty implementation requirements

The approved Gym Leader and Pokémon League specifications establish initial opponent progression targets.

Normal, Difficult and Expert should use distinct battle configurations where appropriate.

**The exact implementation must account for**

* Trainer party composition.
* Pokémon levels.
* Movesets.
* Held items.
* Abilities.
* Natures.
* IVs.
* EVs.
* Battle AI flags.
* Battle style.
* Player item usage.
* Experience progression.

The assistant has been delegated responsibility for designing detailed Trainer configurations.

The owner should not be required to manually approve hundreds of individual moves, items or statistical configurations.

Major creative decisions and significant balance changes remain subject to owner review.

## 4. Proposed difficulty rules — PENDING

The following represents a working design direction rather than final approved settings.

| Feature | Normal | Difficult | Expert |
| --- | --- | --- | --- |
| Opponent strategy | Moderate | Advanced | Competitive |
| Battle style | Switch | Set | Set |
| Bag items during Trainer battles | Allowed | Restricted | Disabled |
| Opponent held items | Selective | Strategic | Competitive |
| Opponent AI | Standard | Advanced | Highest suitable |
| Gym ace level adjustment | Baseline | +1 | +2 |

Exact restrictions on healing items and other bag items remain pending.

The exact availability of difficulty changes after starting the adventure remains pending.

Do not assume that difficulty selection must be permanently irreversible.

If difficulty changes are supported, clearly explain their consequences.

Do not implement automatic difficulty scaling without separate approval.

## 5. Level progression

**The established Normal-mode Gym ace progression is**

| Gym | Leader | Ace level |
| --- | --- | --- |
| 1 | Rowan | 14 |
| 2 | Brockett | 22 |
| 3 | Tessa | 29 |
| 4 | Marin | 36 |
| 5 | Ember | 43 |
| 6 | Astrid | 49 |
| 7 | Morrigan | 57 |
| 8 | Draven | 65 |

The Pokémon League continues progression towards Champion Finn at approximately level 78 on Normal and level 80 on Expert.

The Hollow provides further progression towards level 100.

Experience availability should support these targets through ordinary exploration, Trainer battles and optional activities.

Avoid excessive mandatory grinding.

These opponent progression targets do not automatically establish player level caps.

## 6. Level caps — PENDING

Level caps may be useful for preserving difficulty and supporting Nuzlocke challenges.

**Potential approaches include**

* Optional hard level caps.
* Experience restrictions after reaching a cap.
* Badge-based obedience requirements.
* Challenge-mode-specific level caps.
* No enforced caps in standard gameplay.

The exact level-cap system has not been approved.

**Evaluate how each approach interacts with**

* Legendary starter evolution requirements.
* Experience Share.
* Optional exploration.
* Rare Candy usage.
* Difficulty settings.
* Post-game progression.
* New Game Plus.

Do not introduce mandatory level caps without approval.

**Proposed Eternyx encounter** — Normal 85, Difficult 90, Expert 95. Apply established rules without artificial stat increases. See [Specification 11 §13](MYTHICAL_GUARDIAN.md).
