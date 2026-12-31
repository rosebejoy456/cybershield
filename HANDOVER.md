# CyberShield team handover

Start each AI session with [AGENTS](AGENTS.md). Identify your owner and task. Read [overview](docs/PROJECT_OVERVIEW.md), [status and evidence](docs/PROJECT_STATUS.md), [draft contract](docs/API_CONTRACT.md), your own record and affected peers' records. Check dates, Git and source before relying on any milestone.

| Owner | Proposed branch | Local record |
|---|---|---|
| Gatha | feature/member-1-extension | [Extension](docs/handovers/MEMBER_1.md) |
| Member 2 | feature/member-2-ml | [ML](docs/handovers/MEMBER_2.md) |
| Member 3 | feature/member-3-backend | [Backend](docs/handovers/MEMBER_3.md) |
| Member 4 | feature/member-4-image-processing | [Images and dashboard](docs/handovers/MEMBER_4.md) |

## Standalone folder and migration
Gatha confirmed https://github.com/rosebejoy456/cybershield as the public team repository. On 30 December 2026 the only branch was main at 00570c0 with only README.md. The proposed branches above still need to be checked before creation.

Keep Chrome pointed at the existing standalone folder. From its parent directory, use a separate new checkout for migration.

```sh
git clone https://github.com/rosebejoy456/cybershield.git cybershield
cd cybershield
```

Run the sync checks below and inspect incoming instructions first. If M1's branch is still absent, run `git switch -c feature/member-1-extension --no-track origin/main`. Preserve the team's README.md. Copy manifest.json, content.js, content.css, popup.html and popup.js together into extension/ only after comparing existing files. Reconcile docs, tests and root instructions individually. Leave ml/, backend/, image_processing/ and dashboard/ to their owners. Run `python tests/extension_smoke.py` in the new checkout. Review all changes before requesting push authorization.

Keep the original intact. Test Load Unpacked against extension/ in a separate profile, or disable the old copy first to avoid duplicate listeners. Refresh tabs and rerun tests. A path change may change the unpacked ID. Check any ID-based integration before switching. Roll back by disabling the new copy and enabling the original.

## Sync in the confirmed clone
Run from the repository root.

```sh
git status -sb
git branch -avv
git remote -v
git fetch origin
git log -5 --oneline origin/main
git diff --stat HEAD origin/main -- docs AGENTS.md HANDOVER.md
```

Check available paths with `git ls-tree -r --name-only origin/main`. Read incoming files when present with `git show origin/main:HANDOVER.md` and the corresponding paths. Preserve dirty work before switching. Switch to the assigned branch with `git switch BRANCH`, or use `git switch --no-track -c BRANCH origin/main` only for a new branch absent locally and remotely. Check tracking with `git branch -vv`. With authorization and a clean tree, `git pull --ff-only` updates a branch from its verified same-name upstream. Skip pull for unpublished branches. Stop on divergence. Review main changes separately and coordinate integration via reviewed PRs. No implicit merge, push, reset or force push.

## Integration order and blockers
1. Coordinate directory ownership and review v1 examples. Peer implementations and test results are unknown here. Owners replace onboarding placeholders with evidence.
2. M2 and M3 validate identical feature preprocessing, risk mapping and failures offline. M3 verifies encrypted storage, access boundaries and history.
3. M1 tests worker messaging against M3 using controlled fixtures, including timeouts and stale responses. Keep mock mode visible and separate. M4 passes local image candidates to M1 and connects dashboard to M3.
4. All owners run a controlled end-to-end demonstration and document limitations before internal completion on 31 January 2027. Submission is 7 February 2027.

Script-only navigation, inaccessible frames, unreadable images and external QR devices limit coverage. See each handover for outstanding work. Update individual records immediately and shared documents only when affected. Review git diff, git diff --cached and untracked files before ending.
