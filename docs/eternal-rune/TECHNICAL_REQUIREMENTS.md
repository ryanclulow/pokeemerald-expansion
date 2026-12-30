# Technical requirements and risks

Design Specification 10 · [Roadmap](ROADMAP.md) · [Repository instructions](../../AGENTS.md) · [Build safety](BUILD_SAFETY.md) · [Fork policy](AI_POLICY.md)

These are implementation requirements. The test matrix records required coverage, not execution results. Preserve prior limitations and baseline failures. See the [validation report](VALIDATION.md) for this baseline, [capacity](CAPACITY.md) for measurements and [feature matrix](FEASIBILITY.md) for implementation risks.

## 25. Technical foundation

The project uses the existing pokeemerald-expansion repository.

Development takes place within the owner’s independent fork.

**Primary development branch**

eternal-rune-dev

Preserve the established technical and repository safety requirements.

Do not modify the upstream project.

Do not submit AI-assisted contributions to upstream.

Do not modify or merge into master without explicit owner approval.

Do not distribute compiled ROM files publicly.

Do not enable GitHub Actions without separate review and approval.

Preserve existing attribution, copyright and applicable licensing notices.

Independent fork development does not establish unrestricted rights to redistribute copyrighted Pokémon assets or ROMs.

The project is intended as a non-commercial fan project.

## 26. Development workflow

Use small, manageable development tasks.

**Each task should have**

* A clear objective.
* Defined scope.
* Relevant documentation references.
* Explicit acceptance criteria.
* Appropriate technical validation.
* Build verification.
* Relevant automated tests.
* A summary of changes.
* Documented limitations.
* A reviewable commit or pull request.

Avoid implementing multiple unrelated major systems within a single task.

Avoid large uncontrolled modifications to the repository.

Preserve a stable development branch.

Do not merge changes automatically without owner approval.

The owner acts as creative director and playtester.

The assistant is responsible for detailed design, implementation planning and technical guidance.

Codex performs repository work within its authorised environment.

Do not assume the owner has programming experience.

Minimise unnecessary manual code editing by the owner.

## 28. Testing strategy

The project must maintain a reliable testing process.

Each implementation task should perform relevant checks.

**Potential test categories**

### Build tests

* Successful compilation.
* No unexpected build errors.
* No unexpected linker failures.
* ROM generation within supported limits.

### Gameplay tests

* Correct event progression.
* Correct Trainer parties.
* Correct encounter availability.
* Correct item behaviour.
* Correct evolution requirements.
* Correct difficulty behaviour.

### Regression tests

* Previously functioning features remain operational.
* Existing saves behave as documented.
* Unrelated systems remain unaffected.

### Manual playtesting

The owner should periodically test playable builds in Delta or another appropriate GBA emulator.

Provide clear test instructions.

Do not require the owner to understand internal implementation details to perform ordinary gameplay testing.

## 29. Starter and difficulty test matrix

The game contains three initial legendary starter paths and three difficulty settings.

**This produces nine primary starter-and-difficulty combinations**

| Starter | Normal | Difficult | Expert |
| --- | --- | --- | --- |
| Cosmog | Required | Required | Required |
| Kubfu | Required | Required | Required |
| Type: Null | Required | Required | Required |

**Additional testing is required for**

* Solgaleo.
* Lunala.
* Single Strike Urshifu.
* Rapid Strike Urshifu.
* Silvally.
* Companion starter assignments.
* Alternate-form conversion.
* New Game Plus interactions.

Where practical, automate repeatable tests.

Do not assume a successful test of one starter path establishes correctness for every path.

## 30. Technical limitations and risk management

Maintain a documented register of technical risks.

**Important areas include**

* GBA ROM capacity.
* Available memory.
* Save data capacity.
* Expansion feature compatibility.
* Sprite storage.
* Tileset capacity.
* Map limitations.
* Battle AI behaviour.
* Modern battle mechanics.
* Custom Pokémon integration.
* Dynamic Trainer battles.
* Alternate-form conversion.
* New Game Plus.
* Emulator compatibility.
* Licensing and asset usage.

Identify potential limitations early.

Do not silently remove approved features because implementation becomes difficult.

Where necessary, propose alternatives and explain their consequences.

Do not claim a feature is technically feasible until appropriate investigation has been completed.

### Risk register

The baseline is measured. Feature-level budgets and mitigations remain open. Timing refers to [roadmap milestones](ROADMAP.md). Record evidence, affected features and alternatives before compromising an approved design.

| Risk | Check | Review point |
| --- | --- | --- |
| ROM and working memory | Track build size, memory headroom and peak resource use | 3 and each content expansion |
| Save capacity and persistence | Budget flags and saved fields, round-trip each starter path and verify version handling | 3, before changing save layout |
| Expansion compatibility and modern mechanics | Inspect enabled features, agree generation rules and test interactions including Mega Evolution | 3 and before League work |
| AI and dynamic Trainer battles | Test team selection, switching, items and setup across the nine combinations | 3–7 |
| Sprites, tilesets and maps | Measure graphics storage, palettes, map limits and transitions in the demo | 4 and before scaling up |
| Guardian integration | Verify species data, graphics, cry, mechanics and encounter state against [Specification 11 §§16–18](MYTHICAL_GUARDIAN.md) | Before guardian implementation |
| Echo Trial conversion | Check identity, move reconciliation, persistence and prevention of duplication | 8 |
| New Game Plus | Test confirmation, retained data, resets and exclusivity on disposable saves | 9 after save stabilisation |
| Emulator support | Compare representative saves and gameplay in Delta and other supported emulators | 4 onward |
| Licensing and assets | Record provenance, permitted use and attribution before import or distribution | Every milestone |

### Eternyx — Open technical review

Use the [asset register, capacity questions and test checklist](MYTHICAL_GUARDIAN.md) across all nine starter/difficulty combinations. Investigate persistent states for trial victory, restoration, capture availability and acquisition. Test resets, losses, map exits, no Poké Balls, repeat visits and both credits branches. Validate identifier capacity before any allocation. No support is presumed.

### Priority risks and release gates

| Priority | Exposure | Required evidence before proceeding |
| --- | --- | --- |
| Critical | Nine append-only trainer IDs and no binding for difficulty | M3. Audit trainer aliases and flag reuse, prove three distinct parties without silent fallback. |
| Critical | Block 3 integrity and New Game Plus loss | Before any persistent extension. Validate save migration, checksum coverage, interruption and fallback copies. Never repurpose backup sectors. |
| Critical | Mandatory trades, lost items, Echo and guardian flags | Before each affected chapter. Demonstrate solo reachability and reset/retry from every irreversible state. |
| Important | 6.153 MiB remaining and shared graphics/cry dependencies | M4 onward. Compare ELF/map deltas and peak runtime measurements, then forecast before adding environments. |
| Important | Unverified move sources and coupled AI decisions | Before each boss. Review [set exceptions](BATTLE_REVIEW.md), then playtest all three tiers. |
| Minor | Text fit and cosmetics | Review worst-case prompts and overlays before asset lock. |

## Approved save policy and proposed acceptance tests

Support new Eternal Rune playthroughs. Original Emerald save compatibility is unnecessary. Maintain separate development fixtures and preserve backup sectors exclusively for recovery. Never interpret the backup as a second campaign. Resolve the [SaveBlock3 checksum concern](CAPACITY.md) before placing critical progression there.

For Task 003, design an explicit format identity and version before storing new fields. Distinguish blank storage from unsupported, newer, corrupt or interrupted saves. Refuse unsafe loads with clear recovery information. Never silently overwrite, reinterpret or corrupt incompatible data. Test future Eternal Rune migrations on copies, validate the result before committing it, retain a recoverable source and verify failure leaves the original intact. Confirm old and current version behaviour on every layout change.

## Task 003A allocation register • Emerald

Owner authorisation extends the investigation in [Task 003](TASK_003.md) to implementation of the following two persistent words. No new flags, trainer IDs or structural fields. The ARM layout places both in the second main chunk of SaveBlock1 (logical sector 2), within the existing checksum.

| Owner | Variable | Block offset | Contract |
| --- | --- | --- | --- |
| Save format | VAR_ER_FORMAT, 0x40FB (16635) | 5522 | 0x4552 identifies Eternal Rune (ER) |
| Playthrough | VAR_ER_MODE, 0x40FC (16636) | 5524 | High byte version 1, low byte 0 unset, 1 Normal, 2 Difficult, 3 Expert |

NewGameInitData owns initialisation after event reset. Confirmation may change unset once. Map changes and daily resets must preserve both. Reject missing magic, older or newer versions and unrecognised modes. No migration is authorised. Roll back code and restore a matching pre-change fixture together. Never open a new fixture with an older writable build.

Before allocation, searches of C, headers, scripts, configuration, party sources, assembly, JSON and tests for both names, hex, decimal and VARS_START offsets found only the two unused Emerald declarations and separate FRLG definitions. Direct vars array users include contest graphics and fan club data elsewhere. Map temporaries end at 0x400F, special and testing vars start at 0x8000 and 0x9000. Debug editors and computed script operands can still address arbitrary variables. Repeat the audit on config or generator changes. Do not bind B_VAR_DIFFICULTY to the encoded word.

| Future state | Allocation deferred until its owning feature |
| --- | --- |
| Legendary starter and companions | One choice plus receipt phase, derive companion assignments from the approved matrix |
| Unique items and evolution | Track irreversible receipt separately from possession, derive eligibility from chapter, level and item where possible |
| Field abilities and story | Audit badge permissions and party compatibility before adding unlocks, use chapter variables for mutually exclusive states |
| Eternyx and Echo Trial | Distinguish encounter, restoration, capture, trial completion and one-time conversion |
| New Game Plus | Separate versioned carryover review and recovery tests before any reset |

No numeric reservations in these future rows. Exclude temporary, trainer, system, daily and special flags from general allocation. The backup remains a recovery copy of the same campaign.
