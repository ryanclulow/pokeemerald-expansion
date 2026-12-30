# Capacity audit • Task 002

**Baseline** — Owner fork, Emerald, commit `4ffe4b9fdbfd67fadbf5ab350824278c1172484d`. This matched the remote development head during review. `include/constants/expansion.h` declares 1.18.1, tagged release FALSE. Measured default modern build, not release, FRLG or the test ROM. No optimisation or feature changes. See [validation](VALIDATION.md) for scope.

## Storage measured locally

The standard 32 MiB window starts at 0x08000000 and ends just before 0x0A000000. The file is **33,554,432 bytes**. The linker occupies **27,102,352 bytes (25.847 MiB, 80.77%)** through 0x099D8C8F. **6,452,080 bytes (6.153 MiB, 19.23%)** remain addressable. This is a ceiling before future alignment and growth, not a guarantee that all planned content fits.

| Linked region | Start in ROM | Bytes |
| --- | --- | ---: |
| .text | 08000000 | 2,391,384 |
| script_data | 08247D58 | 1,248,452 |
| .rodata.compound_string | 08378A1C | 378,093 |
| Inter-section alignment | 083D4F09 | 7 |
| .rodata | 083D4F10 | 23,082,096 |
| Initial IWRAM image | 099D8380 | 2,316 |
| Initial EWRAM image | 099D8C8C | 4 |

Method: use the load addresses from `arm-none-eabi-objdump -h pokeemerald.elf` and `ld_script_modern.ld`. Count the two RAM initialisers once, ignoring aliases .data.iwram/.data.ewram, NOLOAD, debug data and ELF file offsets. Maximum load end less origin agrees with ld --print-memory-usage. The map's ROM-addressed *fill* records total 2,425 bytes inside the span. They are not a second free pool. Direct binary inspection found every byte at file offsets 27,102,352 through EOF equal to FF after gbafix -p. Subtracting padding without inspecting the ELF can miscount real data.

### Measured contributors

Map input sections and symbol ranges below **overlap**. Do not sum rows. Object names refer to linked .rodata unless indicated. Graphics include compressed and shared content. These are costs in this build, not removal savings.

| Evidence | Bytes | Meaning |
| --- | ---: | --- |
| data/sound_data.o | 10,470,164 | Voice groups, sample banks, tables and cries |
| Cry_Bulbasaur to DirectSoundWaveData_register_noise | 9,435,816 | Contiguous cry span including alignment, 1,159 Cry_ labels in nm, see sound/direct_sound_data.inc |
| sound/songs/ input .rodata | 684,080 | Sequence objects separate from shared samples |
| src/pokemon.o | 6,128,168 | Mixed species module including referenced data |
| gSpeciesInfo | 415,536 | 1,574 × 264 bytes including egg |
| gMovesInfo | 59,840 | 935 × 64 bytes |
| gTrainers | 133,380 | Difficulty-indexed descriptors, excludes separate parties |
| gMonFrontPic_, gMonBackPic_ | 1,596,684 and 897,072 | Sized symbols, unique address within each prefix |
| gMonIcon_, gMonPalette_, gMonShinyPalette_ | 705,772 / 46,968 / 44,952 | Same prefix method, excludes unnamed graphics |
| src/graphics.o | 937,928 | Shared graphics object |
| data/maps.o and data/map_events.o | 687,564 and 101,956 | Layouts, headers, connections and event data |
| src/tilesets.o | 688,440 | Tileset data, separate from animation code |
| data/event_scripts.o | 987,840 | script_data, includes inherited events |
| data/battle_anim_scripts.o | 241,877 | Animation scripts alone |

Reproduce with `arm-none-eabi-nm -S pokeemerald.elf` (hex size column), and input size column in pokeemerald.map for .rodata and script_data in the 08–09 ROM window. End minus start for cries is 0x09909D2C minus 0x0900A284. Rebaseline on each toolchain, configuration or content change.

## Runtime and persistence

| Memory | Static use | Physical remainder | Limitation |
| --- | ---: | ---: | --- |
| EWRAM | 226,992 / 262,144 | 35,152 | Includes gHeap, 115,968 bytes already reserved by include/malloc.h and src/malloc.c. Fragmentation and peak allocations unmeasured. |
| IWRAM | 28,016 / 32,768 | 4,752 | .iwram plus 4 alignment bytes and 25,696 BSS. src/crt0.s starts system SP at end minus 448 and IRQ SP at end minus 96. Only 4,304 bytes to system SP before stack use. |

Measure stack high water and largest contiguous heap allocation in battles, party, credits and transitions before increasing statics. ROM slack cannot pay for runtime buffers.

`include/save.h`, `src/save.c` and `include/global.h`: 32 sectors × 4,096 = 131,072 bytes. Two alternating 14-sector copies protect **one** playthrough. Sectors 28–31 are special (Hall of Fame, Trainer Hill, recorded battle). Each sector holds 3,968 main bytes, 116 for block 3 and 12 footer. The static assertions cap each structure independently.

| ARM structure | Size | Ceiling per copy | Structural margin |
| --- | ---: | ---: | ---: |
| SaveBlock1 | 15,568 | 15,872 | 304 |
| SaveBlock2 | 3,884 | 3,968 | 84 |
| SaveBlock3 | 4 | 1,624 | 1,620 |
| PokemonStorage | 34,144 | 35,712 | 1,568 |

Measured using a disposable ARM compilation to assembly of integer sizeof values, including global.h and pokemon_storage_system.h with `-iquote include -DEMERALD -DMODERN=1 -DTESTING=0 -std=gnu17 -mthumb -mabi=apcs-gnu -march=armv4t`. Compare with src/save.c assertions, not padded load buffers. Margins are neither contiguous nor migration-safe. Expanding structures consumes RAM and may change checksum coverage, offsets or compatibility. Prefer audited existing vars and flags. For block 3 first prove versioned defaults, sector handling, checksum coverage and old-save migration on copies. Never use the backup slot as a second campaign. include/config/save.h offers optional feature reclamation, all cited decisions require separate review.

### Identifiers and scarce state

- include/constants/species.h has a custom insertion point after 1572. Egg and NUM_SPECIES are 1573. include/pokemon.h stores 11 bits per species and each move. Up to 474 additional contiguous species values before a moving egg would exceed 2047. This is a packing bound only. Verify all callers, tag offsets, National order, seen/caught bits and migration. No Eternyx ID assigned.
- include/constants/moves.h counts 848 ordinary slots including zero, 935 including special moves. At most 1,113 more 11-bit values before accounting for special sentinels such as MOVE_RANDOM_TEACHABLE, narrower consumers and generated indexes. Do not insert blindly across Z/Max ranges. Held item is 10 bits. Check item IDs and bag pockets independently.
- ARM constants give 2,400 flags and 256 16-bit vars. include/constants/flags.h marks 372 FLAG_UNUSED_0x names. Only 250 ordinary candidates from 0x020–0x4FF, 70 system-range candidates and 52 daily slots. Exclude temporary, system, daily, trainer and special slots from normal story budgeting. include/constants/vars.h marks 22 VAR_UNUSED_0x in 0x4010–0x40FF. Exclude map temporaries 0x4000–0x400F. These are labels, not proven vacancies. Search aliases, numeric script uses and configs before allocation.
- **Critical for expansion** — include/constants/opponents.h declares 855 of 864 Emerald trainer slots, only nine append positions with current 0x500–0x85F flags. Reuse retired IDs only after a full reference audit, or design a versioned separate defeat bitmap. Reuse a trainer's logical identity across difficulty rows. Growing the range in place moves system flags.

## Maps, presentation and text

- data/maps/map_groups.json lists 935 entries across 75 groups (largest 123). include/constants/maps.h packs 8-bit group and number with reserved values. data/layouts/layouts.json has 785 layouts, largest padded footprint 9,400. include/fieldmap.h and src/fieldmap.c require (width + 15) × (height + 14) ≤ 10,240 halfwords in the backup buffer. Split large areas and test seams, borders, warps and reloads.
- Emerald tilesets share 1,024 tiles and 1,024 metatiles, 512 primary each, eight tile entries per metatile. Six primary palettes out of 13 map palettes. Budget per loaded scene. GBA hardware has 96 KiB VRAM and separate 256-colour BG and OBJ palette banks. For 4bpp, 16 entries per banked palette including transparency. include/sprite.h sets 64 software sprites. OBJECT_EVENTS_COUNT is 16 active object events, not a map-wide NPC quota. Test weather, followers, OAM, transitions and cutscene crowds together.
- 240 × 160 screen, variable glyph widths, control codes and placeholder expansion matter. include/constants/global.h sets Pokémon name length 12, move 16 and item 20. Eternyx and Eternal Rune fit those counts. Measure the actual text windows with src/text.c and src/fonts.c, especially Type: Null, long choice descriptions, the guardian entry and credits. Check encoded bytes, line breaks and actual palettes in emulator. No artwork or script budget is proven.

## Optimisation order and feasibility

1. First measure deltas for one town, one route, one battle and one cutscene. Record linked and compressed size, frame stalls, stack, heap, save usage and emulator results. Reuse terrain, palettes, animation primitives and existing sound where permitted. A 64 × 64 two-byte block grid alone is 8,192 raw bytes before events, border and shared assets. Do not infer a whole-region budget from that example.
2. Encounter edits alone only change encounter records. They do **not** unlink the species table, graphics pointers, evolutions, cry includes, Pokédex, trainers, gifts or facilities. After roster and opponent reconciliation, trial family/form switches in include/config/species_enabled.h on an isolated authorised build. src/data/pokemon/species_info and sound/direct_sound_data.inc have family guards. Check cross-generation relatives, transformations, icons, test overrides, cries, recorded teams and saves. Measure release and development separately. The fixed indexed span can remain even when entries are empty.
3. Measure shared or modified cries (P_MODIFIED_MEGA_CRIES), optional gender assets and unused forms before cutting content. Keep Mega Absol and all approved forms. Removing song sequences may leave voice groups and samples linked. Audit song tables, scripts, shared banks and attribution. Audit animation IDs, copied moves, Metronome, tutors and shared effects before pruning animations.
4. Replace inherited maps incrementally only after tracking layouts, scripts, tileset sharing, spawn/heal points, Fly, connections, credits, save positions and tests. For unused facilities or mechanics follow references through tables, scripts and save layouts first. Linker garbage collection already runs but shared tables and assembly include units keep live references. No resources changed in this audit.
5. **Scope judgement** — A bounded demonstration is credible now. The full game is conditionally plausible. Graphics/audio production, maps, branching scripts and nine-path regression coverage are separate workloads. There are at least 117 boss/path observations for eight Gyms plus five League fights across nine paths, before retries, evolutions and endings. No reliable calendar or final size estimate exists without a representative build. Reforecast at milestones 4, 6 and 8. Protect the original region, cast, starters, all bosses, three modes, Mega Evolution, The Hollow, Eternyx and New Game Plus. Defer automated challenge modes, wearable cosmetics, extra Paradox encounters, bespoke shiny effects and an elaborate quest UI first if production or measured capacity requires it.

### Integrity warning

In src/save.c the sector writes call CopyFromSaveBlock3 separately, then CalculateChecksum(data, size). Read verification uses the main data and locations[id].size. These checks do not cover the separate saveBlock3Chunk. Do not entrust irreversible grants or resets to block 3 without an integrity and recovery design. Enabling USE_DEXNAV_SEARCH_LEVELS would itself request NUM_SPECIES bytes in include/global.h, leaving little of that apparent margin.

## Task 003A • default Emerald

Measured from the clean development base 043c53ed7a and the [003A build](VALIDATION.md) with the same ARM GCC 14.2.1 toolchain. Linked span includes RAM initialisers. The padded image is still 32 MiB.

| Bytes | Before | After | Change |
| --- | ---: | ---: | ---: |
| Linked ROM | 27,102,352 | 27,103,128 | +776 |
| ROM remaining | 6,452,080 | 6,451,304 | −776 |
| Static EWRAM | 226,992 | 226,992 | 0 |
| Static IWRAM | 28,016 | 28,016 | 0 |

The exclusive ROM end moved from 0x099D8C90 to 0x099D8F98. SaveBlocks 1/2/3 and PC storage remain 15,568 / 3,884 / 4 / 34,144 bytes. Two existing words now have [owners](TECHNICAL_REQUIREMENTS.md), leaving 20 labelled unused Emerald variables. No flag or trainer growth. Static margins still include no allowance for stack peaks, heap fragmentation or scene-specific demands. Profile on hardware or an emulator before escalating content.
