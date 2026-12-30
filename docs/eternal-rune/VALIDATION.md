# Task 002 validation record

## Build and scope

The only repository changes are Markdown. See [capacity measurements](CAPACITY.md) for the exact development base, tool inputs and linked section boundaries. The first shell lacked the ARM toolchain on PATH. Loading the workspace toolchain resolved that environment error. ARM GCC 14.2.1 completed the incremental Emerald build and relink. No fresh clean build was performed.

```sh
source /workspace/.arm-tools/activate
make -j3 -O all
make -j3 -O check
```

The fork’s earlier foundation PR #1 reported 80.77% ROM usage and libpng warnings on an earlier clean build. That report provides no named regression failure list for comparison. The current measurements use this checkout’s own link. No hosted jobs or artifact uploads were requested.

## Local regression coverage

Five prefix runs on temporary copies of the headless test ELF passed all 34 cases (Spikes 4, Filter 1, Mega Evolution 5, Illusion 13, Unburden 11). These overlap the full suite. The test configuration overrides production settings in include/config/test.h. These checks exercise inherited engine behaviour. They do not validate future Aevora content, progression, save migration or cartridge performance. No playable demo or end-to-end playthrough exists in this change.

## Documentation checks

Check the [candidate register](SPECIES_REGISTER.md) and [Expert sets](BATTLE_REVIEW.md) against their counting and compatibility assumptions before revising them. Run the documentation index check from the repository root with `python3 .github/docs_validate/inclusive_summary.py`. Check relative links, table widths, staged paths and whitespace before commit. Keep binaries and local analysis files out of version control.

The original 28 topic files passed the index check. All 388 relative link targets exist and 99 tables have consistent column counts. Independent National number counts reproduced 328, 373 and 381 surface scenarios and 37 additional Hollow species.

## Full suite on unchanged engine sources

The headless runner reported 6,110 total, including 5,690 passed, 18 known failures, 9 expected failures and 393 TODOs. No unexpected failures or new regressions were observed. TODOs give no passing coverage. The summary counts nine expected failures but only seven lines explicitly end in EXPECTED_FAIL. The list below covers the separate known failures. No separate before-and-after comparison was run.

### Known baseline failures

- AI uses Dynamax -- AI does not dynamax before using a utility move
- AI uses Dynamax -- Max Moves are scored based on max move effects, not base effects
- AI uses Helping Hand if the ally does notably more damage
- AI will not use Protect if its left ally is about to trigger Justified with Beat Up
- AI_SMART_MON_CHOICES: AI sees its own terrain setting ability's effect on failed moves when considering switchin candidates
- Anger Point triggers when a substitute takes the hit (Gen4)
- Anger Shell does activate if move is boosted by Sheer Force (Champions)
- Anticipation treats Hidden Power as its dynamic type (Gen6+)
- Berserk does activate if move is boosted by Sheer Force (Champions)
- Color Change does activate if move is boosted by Sheer Force (Champions)
- Cud Chew activates after being affected by a flung Berry
- Defog fails if target has minimum evasion stat change behind Substitute (Gen4)
- Defog lowers evasiveness of target behind Substitute (Gen4)
- Embargo blocks an affected Pokémon's trainer from using items
- Mirror Armor lowers Speed of the partner Pokemon after Court Change was used by the opponent after it set up Sticky Web
- Neutralizing Gas fainting as Discharge's ally restores Sheer Force before opposing secondary effects
- Neutralizing Gas fainting as Discharge's foe allows 30% paralysis on the attacker's ally
- Sleep Clause: Sleep clause is deactivated when a sleeping mon is sent out and transforms into a mon with Insomnia / Vital spirit

## Final owner update

The incremental default build passed again at 27,102,352 occupied ROM bytes. Targeted headless checks passed Mega Evolution (5) and Filter (1). The full suite above is the preceding Task 002 run on the same engine sources. This documentation-only follow-up did not repeat the full suite or playtest unimplemented features. No new failures were observed.

Final documentation checks covered 28 pages, 402 local link targets and 100 tables. The candidate register includes all 18 immediate types before Rowan and 45 species across 15 traditional families. Encounter rates and playability still require testing.

## Task 003A • technical foundations

Remote eternal-rune-dev resolved to 043c53ed7a0a0a84b88960016e39524b10a2d42b, the merge of PR #2. Used a clean detached worktree for the baseline and an isolated build copy for the changed ROM. The pre-existing local ROM stayed untouched. ARM GCC 14.2.1, default Emerald, make -j3 -O all. Both builds passed. Baseline emitted 209 libpng bKGD invalid-index warnings. See [linked deltas](CAPACITY.md) and the [state register](TECHNICAL_REQUIREMENTS.md).

### Reproduction

Run from the repository root with ARM tools on PATH. Install Python unicorn 2.1.4 in an isolated environment for the linked ROM checks. Run Python with assertions enabled.

```sh
make -j3 -O all
python3 dev_scripts/check_rune_allocations.py
python3 dev_scripts/test_rune_save.py
make -j3 check TESTS="Eternal Rune"
make -j3 check
python3 .github/docs_validate/inclusive_summary.py
git diff --check
```

The baseline linked ROM passed new-game initialisation, save and reload using emulated flash. The baseline Spikes subset passed 4/4. The allocation audit and three new mGBA tests passed. Existing disposable trainer 5 selects level 50, 1 and 99 respectively, and the partner selects the matching row. These are row markers only. Trainer 1 lacks the two variants and is rejected on both. Test-only configurations cannot establish production battle behaviour.

The ROM fixture executes linked ARM code with the real save layout, a 128 KiB in-memory flash image, simulated flash access and BIOS copies, and a stubbed RTC reset. It uses no external save files. Passed fresh unset, invalid confirmation, three locked choices, adjacent variable and defeat persistence, invalid RAM writes, missing magic, older and newer versions, invalid mode, damaged main bytes, invalid ID, torn signature, inconsistent counter, interrupted first write, valid backup recovery and byte-for-byte comparison after refused loads and writes. Mutating the separate Block 3 chunk still passes the inherited checksum. Keep irreversible state out of it. The two recovery messages fit the main menu window under the linked font metrics.

Only erased main slots count as empty. All 14 logical sectors must be present with valid bounds, signature, generation, slot parity and checksum. A damaged slot with a valid peer uses the inherited recovery warning. For a structurally complete selected generation, validate the version and mode before restoring party and objects. An incompatible selected generation blocks continuation and writes even when a previous copy exists. Preserve the source file, restart with a compatible build and copy or use separate fresh storage. No conversion, automatic erasure or second campaign. The checksum detects accidental damage only. Future layout changes need separate migration and interruption tests.

No manual Delta or cartridge playthrough, link-session test, physical power cut, stack high-water or heap fragmentation measurement. Selection UI, actual boss entry and the starter matrix are future work.

### Headless comparison

| mGBA run | Total | Passed | Known failing | Expected failures | TODO | Unexpected failures |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PR #2 merge | 6,110 | 5,690 | 18 | 9 | 393 | 0 |
| 003A | 6,113 | 5,693 | 18 | 9 | 393 | 0 |

The 18 named failures match the Task 002 list above. Both runs also passed all 31 targeted cases from trainer_control.c (21), Spikes (4), Mega Evolution (5) and Filter (1). Subsets overlap the suite. TODOs supply no coverage.

Used a copy of the baseline headless ELF with the filter cleared for the full comparison. The incremental test build used make -j3 -O -o include/constants/vars.h check to reuse unaffected objects after renaming two previously unreferenced constants. Production used normal dependency tracking. The full suite preceded a text-only shortening of the two recovery messages. Rebuilt production and reran linked flash and message checks, then rebuilt the test ELF and passed all three Eternal Rune cases again.
