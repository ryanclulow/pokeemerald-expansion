# Build and distribution safety

## Workflow audit for Task 001A

| Workflow | Behaviour after the change |
| --- | --- |
| [CI](../../.github/workflows/build.yml) | Builds Emerald, FireRed, LeafGreen and the release configuration. Runs tests, the build gate and documentation checks. The token has read-only contents access. Caches list individual host tools. The Emerald artifact upload was removed. |
| [Docs](../../.github/workflows/docs.yml) | A push to master builds and uploads the docs/book directory as a Pages artifact and can deploy it. Keep binaries out of the book. |
| [Labels](../../.github/workflows/labels.yml) | Checks labels and handles the contributor bot. No build or publication. |

The [Makefile](../../Makefile) release target builds locally on the runner. No reviewed workflow creates a GitHub Release. Read-only repository permissions alone cannot prevent artifact uploads. The safeguard is removal of the upload step.

## Transition for PR 1 on iPhone

1. Keep the PR in draft. In Safari sign in as the fork owner and open [Actions settings](https://github.com/ryanclulow/pokeemerald-expansion/settings/actions). If needed use the page menu and Request Desktop Website. Record the current selection under Actions permissions. If enabled, choose Disable actions and tap Save. Reload to verify. This affects every branch.
2. Open [Actions](https://github.com/ryanclulow/pokeemerald-expansion/actions) and check for queued or running builds. Open each risky run and use the menu to cancel it. Inspect completed runs for artifacts, especially eternal-rune-emerald-rom. Remove any ROM artifacts using the trash icon and check [Releases](https://github.com/ryanclulow/pokeemerald-expansion/releases) for binaries. Disabling Actions does not retract previous downloads.
3. In [PR 1](https://github.com/ryanclulow/pokeemerald-expansion/pull/1) verify the base is eternal-rune-dev. Under Files changed confirm the entire Emerald upload step is deleted and no publication replaces it. Review all workflow changes before marking ready. Only merge with owner approval. Keep Actions disabled through the merge. If required checks block it, stop and arrange a reviewed run of the corrected workflow. Preserve branch protections.
4. On the merged branch inspect all workflows again. Check other active branches and open PRs for older uploads. Restore the previous Actions setting only after these checks. If previously disabled, leave it disabled pending an owner decision. Check the first subsequent CI run for successful builds and tests and no ROM artifacts. Events missed while disabled will not replay automatically.

## Future development

Opening, reopening or updating a PR can run CI even in draft. Marking ready alone is outside the current CI triggers. Merging pushes to the target branch. CI watches pushes to master, upcoming and eternal-rune-dev. Do not rely on skip directives or rerun old revisions with upload steps. Review the exact revision before any manual run.

For each workflow update or upstream import, inspect action inputs, cache paths, build scripts, archive contents and network uploads before pushing. Pause Actions first if an unsafe revision could run. Keep generated files out of Git, documentation, logs, caches, releases and artifacts. Never include a ROM in a bug report.

For personal emulator testing, follow [INSTALL.md](../../INSTALL.md), run `make -j3 -O all` from the root and open the local `pokeemerald.gba` in mGBA. Back up saves first. Run `make -j3 check` for automated tests. See [AGENTS.md](../../AGENTS.md) for review requirements.
