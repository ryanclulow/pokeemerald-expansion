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
