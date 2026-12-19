DRAFT, not final

# Artifact

INFO 7375 final project packet, document 8 of 10. Started Dec 17, 2026 on branch
`final/info7375` with the spec of `make final-verify` (step 7). The rest of this document comes
in Phase 6.

## `make final-verify` (spec, Dec 17, 2026)

One command, run from the repository root, that checks offline what this packet says can be
rerun. It runs every step below in order, even after a failure, so one run shows every result.

1. **`make check`**: pytest, vitest, ruff, eslint, mypy and tsc, as the pre-commit hook runs
   them.
2. **`make eval`**: the plan and question evals on replay. On a fresh clone the question eval's
   sheets are not in `data/`, so `make eval` runs `make demo-sheets` itself first (mock mode, no
   network, nothing spent) and says so. `make eval` fails when a replay suite did not run or
   no longer reproduces. Before this change it exited 0 with "did not run" in its table.
3. **`make heldout`** (added Dec 18, 2026, Deepak's decision, tracker rev 554): the frozen
   deterministic held-out cases in `eval/heldout/deterministic-cases.md`, offline, on the mock
   client, through `eval/heldout/run_deterministic.py` and `eval/heldout/intents.heldout.test.ts`.
   It fails unless the only cases that miss their frozen expectation are the two recorded in
   `packet/evidence.md` (H-PB-4 and H-PB-8). The held-out test file is not part of `make check`.
   The live held-out questions are not run here.
4. **The four e2e scripts** (`plan_e2e`, `fix_e2e`, `ask_e2e`, `explore_e2e`) in headless
   Google Chrome on the mock API, when Chrome is installed. Without Chrome each is reported as
   skipped, which is not a failure.
5. **The course packet validator** on `packet/`: `scripts/course_packet_validator.py`, a copy
   of the course repository's `lessons/15-supervised-capstone/code/main.py` at commit
   `fa20c7084368105133747b5e04375b6d5ac1ee7b`, logic unchanged, with its source URL and that
   commit in a header comment. It fails while any of its ten documents is missing from
   `packet/` or holds fewer than 40 characters. At the step 7 run on Dec 17, 2026 it failed,
   as expected: `brief.md`, `data-boundary.md`, `pre-mortem.md`, `audit-note.md` and
   `transfer-reflection.md` did not exist, and no placeholder was made for them. `brief.md`
   exists since then as a draft, which the draft guard below still fails.
6. **The draft guard** (added Dec 17, 2026, Deepak's decision): it fails while any of the ten
   packet documents still starts with the line "DRAFT, not final", and names each one. A
   missing document is the validator's to report.
7. **The link checker**, `scripts/check_links.py`: every relative link in `README.md` and in
   `packet/` (raw evidence apart) must name a file or folder in the repository, and a `#anchor`
   must name a heading of the Markdown file it points to. External links are listed, not
   fetched.

**Logs.** Each step's raw output goes to
`packet/evidence/raw/<date>-<short commit>-final-verify-<step>.txt`. The short commit comes
from git, with `-dirty` added when the working tree has uncommitted changes. Each log starts
with the line "Raw output; local home path replaced with ~, host name with `<host name>` and LAN
addresses with `<LAN address>` on <date>.", then the command, its exit status and its time. The
home path, this machine's host names and its LAN addresses are replaced throughout
(`scripts/redact.py`). The summary table is saved as `...-final-verify-summary.txt`.

**Result.** One summary table: step, result (pass, FAIL or skipped), seconds, log. The command
exits non-zero when any step fails.

**Offline.** `LIVE` is unset for every step and `UV_OFFLINE=1` is set, so no step makes a live
Meta call and uv fetches nothing. The e2e scripts and `make eval` use the mock API.

**Not in scope.** Live calls, the phone, Gate B, and installing dependencies (`uv sync` and
`npm ci` come before, as in the README).
