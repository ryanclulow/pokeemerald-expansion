# Pokémon Eternal Rune

## Before editing

- Fetch and verify `origin/eternal-rune-dev`. Start task branches there and target that branch for review. Stop if unavailable. Leave `master` alone.
- Check `git status --short` and preserve existing changes, local ROMs and saves.
- Read the [master development bible](docs/eternal-rune/MASTER_DESIGN.md) and the relevant [topic notes](docs/eternal-rune/README.md). Treat goals as design intent. Verify implementation separately in the source.
- Keep unresolved choices marked **Pending**. If sources conflict, record the conflict and seek a decision before implementing it. Update the relevant notes and changelog when decisions change.
- Follow the [fork AI policy](docs/eternal-rune/AI_POLICY.md). AI assistance is authorised inside this fork only. Never send AI-assisted contributions or reviewer communications upstream.

## Build from the repository root

Follow [INSTALL.md](INSTALL.md) for your platform. Linux builds use GNU Make, a host C/C++ toolchain, ARM GNU binutils and GCC (`arm-none-eabi`), newlib, libpng development headers and Python 3. Put the ARM tools on PATH or pass `TOOLCHAIN=/path/to/toolchain` pointing to the directory containing `bin/`.

Run `make -j"$(nproc)" -O all` on Linux to produce `pokeemerald.gba`. Reduce the job count on memory-limited hosts. Use a fresh checkout for baseline verification. Keep generated ROMs, objects and tool binaries out of commits.

## Code and verification

- Follow [the style guide](docs/STYLEGUIDE.md). Use four spaces in C and headers, PascalCase for functions and structs, camelCase for fields and variables, g/s prefixes for global/static variables and uppercase constants with underscores.
- Match adjacent files in `src/` and `include/`. Check `include/config/` for existing options. Edit source data instead of generated build files. Keep unrelated changes separate.
- Check the diff against the development base and run `git diff --check` before staging. For documentation, verify relative links and check decisions against the bible.
- For game changes, build the ROM and run relevant regression tests. For example, use `make check TESTS="Spikes"` for Spikes and `make -j3 check` for the full suite. Add coverage following the [testing guide](docs/tutorials/how_to_testing_system.md).
- Exercise affected player paths in an emulator when automated tests do not cover them. Report commands, results, skipped checks and blockers in the review notes.

## Build and distribution safety

- Follow the [workflow audit and merge procedure](docs/eternal-rune/BUILD_SAFETY.md) before updating branches with old workflows, requesting review or merging. Obtain explicit owner approval for each merge.
- Keep ROMs and playable binaries local or on ephemeral build runners. Never publish them through artifacts, releases, Pages, caches, logs or commits. Cache only the named host tools. Review workflow and build-script changes before pushing, including upstream imports.
- Include new documentation pages in [the book index](docs/SUMMARY.md) and run `.github/docs_validate/inclusive_summary.py` from the root. Confirm the CI build and test jobs remain intact.
