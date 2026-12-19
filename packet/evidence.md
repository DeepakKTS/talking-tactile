DRAFT, not final

# Evidence

INFO 7375 final project packet, document 7 of 10. Draft started Dec 17, 2026 on branch
`final/info7375`. This version holds only the evidence for code change 1 (the gate binding).
The held-out evaluation, the failure cases and the controlled failure come later.

Each item names its evidence class: code inspection, fixture or mock output, live model
output (recorded, dated), or human observation (who, when). Nothing here is a live model call.

## Code change 1: the check is bound to what the teacher saw

Contract and tests: [`plan.md`](plan.md), "Contract 1". Decisions: `TRACKER.html`, Dec 17,
2026, the "INFO 7375" decisions from "code change priority 1, gate binding" to "nested parts
(option A)".

### Before the change

- **Probe of Dec 17, 2026, on the code at `219bf15`.** Fixture or mock output.
  [`evidence/raw/2026-12-17-phase2-gate-probe.txt`](evidence/raw/2026-12-17-phase2-gate-probe.txt),
  made by [`evidence/raw/2026-12-17-phase2-gate-probe.py`](evidence/raw/2026-12-17-phase2-gate-probe.py).
  Probe B: a part checked on a letter-size job stayed touchable on an A4 job of the same
  figure, though its outline moved. Probe C: the published `regions.json` held no record of
  what was approved. Probe A was inconclusive.
- **The contract tests before the implementation.** Fixture or mock output. Of 15 tests, 1
  failed on behavior as written, 9 only at the missing `seen` field and 5 only at the missing
  module. [`plan.md`](plan.md), "Honest limit of these tests before the implementation".

### After the change

- **`make check`** on the working tree before the commit. Fixture or mock output.
  [`evidence/raw/2026-12-17-step4-make-check.txt`](evidence/raw/2026-12-17-step4-make-check.txt).
- **`make demo-sheets` and `make eval` from a fresh copy** (tracked files only, no `data/`,
  no `.env`). Fixture or mock output.
  [`evidence/raw/2026-12-17-step4-fresh-demo-sheets-and-eval.txt`](evidence/raw/2026-12-17-step4-fresh-demo-sheets-and-eval.txt).
  Both demo sheets published as version 1, and each `regions.json` is byte for byte the
  committed `fixtures/qa/<figure>_v4_regions.json`. `make eval` reproduced the part plan for
  every public figure and the question eval apart from timings. Each published version holds
  an `approvals.json`: 11 parts for the heart, 5 for the brain.
- **The four e2e scripts** in headless Chrome on the mock API. Fixture or mock output.
  [`fix_e2e`](evidence/raw/2026-12-17-step4-fix_e2e.txt),
  [`plan_e2e`](evidence/raw/2026-12-17-step4-plan_e2e.txt),
  [`ask_e2e`](evidence/raw/2026-12-17-step4-ask_e2e.txt),
  [`explore_e2e`](evidence/raw/2026-12-17-step4-explore_e2e.txt).

### Defect found and fixed in code change 1

Before code change 1, the per-part "Mark X checked" button on the Author page did not send a
check. It sent a rename of the part to the label it already had: `onEdit(r, { op: "label",
label: r.label }, ...)` at `apps/web/src/author/Review.tsx:441` in commit `88b7173`, the same
line since commit `903e500` (Oct 24, 2026). The Author page test asserted that body
(`apps/web/src/author/AuthorPage.test.tsx:436` in `88b7173`). It made the part touchable only
because a rename counted as approval then. Each press also stored a rename edit the teacher
did not ask for. Evidence class: code inspection, Dec 17, 2026.

Fixed in code change 1: the button sends `{ op: "check", seen }` through the same function as
"Mark all parts checked", and the test asserts that body. Under the new rule a rename approves
nothing, so the old button would have left the part untouchable.

### What this evidence does not show

- **Option A on a real figure.** No published demo sheet has nested regions: the heart's
  version 4 has 12 regions, 11 touchable, the untouchable one the septum spill suggestion
  `s1`, and no region with a parent; the brain's has 5 regions, all touchable, none with a
  parent (code inspection of `fixtures/qa/heart_v4_regions.json` and
  `fixtures/qa/brain_lobes_v4_regions.json`, Dec 17, 2026). So option A's effect is shown
  only by the synthetic tests: `r2` inside `r1` through the API, and plain records in
  `services/api/tests/test_approvals.py`.
- **A part id that comes to name another part** after a re-run. The mock replays one fixed
  order, so no test reproduces it; the fingerprint rule covers it by construction.
- **That a person looked.** The record proves which draft the page had loaded when the check
  was sent, not that anyone read it. There are no accounts.
- **The Author page in a browser by a teacher.** The page changes are covered by vitest and
  by the e2e scripts' scripted clicks, not by a person.

## Code change 2: the budget stop

Contract and tests: [`plan.md`](plan.md), "Contract 2". Decision: `TRACKER.html`, Dec 17,
2026, "INFO 7375: budget stop".

### Before the change

- **Found in Phase 2, Dec 17, 2026.** Code inspection. `CostMeter.check()`
  (`services/api/app/meta/cost.py:61`) is never called in `services/api/app/`; only the unit
  test `services/api/tests/test_meta.py:116` calls it. A live call records its cost after the
  response (`services/api/app/meta/live.py:245-249`). The cost module's docstring
  (`cost.py:1-3`) and `docs/SECURITY.md:38` describe a budget stop that does not run. So the
  $150 budget was tracked, not enforced.
- **No documented maximum output for `muse-spark-1.3`.** Code inspection, Dec 17, 2026: a
  search of every tracked text file found none; the Spark docs read on Oct 24, 2026 give only
  team rate limits (`spikes/muse-spark.md:23`). So the worst case needs an output cap the code
  sends.
- **An output cap breaks mock replay as the recordings stand.** Fixture or mock output, Dec 17,
  2026, in a scratch copy: with only the cap added to both S1 requests and S1's cache key,
  `make demo-sheets` stopped at S1 with HTTP 599 "no recording" and `make eval` failed; the
  unchanged copy passed both. Replay matches the whole sanitized request body
  (`services/api/app/meta/record.py:182-198`), and no S1 recording holds a cap.
  [`evidence/raw/2026-12-17-step5-replay-proof.txt`](evidence/raw/2026-12-17-step5-replay-proof.txt).
- **Live calls already persist their cost.** Code inspection: every live call appends a line
  with its `cost_usd` to `eval/live/ledger.jsonl` (`services/api/app/meta/live.py:6-8`,
  `:245-249`), the API process included (`services/api/app/meta/client.py:127-132`), but a new
  `CostMeter` starts at $0 (`services/api/app/meta/cost.py:32`). The ledger's total on Dec 17,
  2026 is $5.42 over 1,038 lines.
- **Empirical bounds for the Spark worst case.** Live model output, recorded Oct 28 to Nov 4,
  2026 (UTC), read from `eval/live/ledger.jsonl` and `fixtures/recorded/` with no new call: the
  largest S1 completion is 12,220 tokens (ledger line 293), and the largest prompt left after
  the text-byte bound is 3,571 tokens per image (ledger line 66).
  [`evidence/raw/2026-12-17-step5-ledger-bounds.txt`](evidence/raw/2026-12-17-step5-ledger-bounds.txt).
  From them Deepak approved an S1 output cap of 25,000 tokens and an image ceiling of 8,000
  tokens on Dec 17, 2026 ([`plan.md`](plan.md), "Contract 2").
- **A response cut at the output cap is not detected.** Code inspection, Dec 17, 2026: no code
  in `services/api/app/` reads `finish_reason`. A cut S1 response whose content parses is used
  as if whole; a cut answer that parses is returned. Every recorded Spark response reports
  `finish_reason` "stop" (111 choices); none reports a cut, so the cut value "length" the
  tests use is assumed, not documented. The live evidence that cuts happen is
  `eval/qa/VOICE.md:93-96` (a 400-token cap cut 3 of 12 answers, not recorded). A second
  trigger, completion tokens at or above the cap, does not depend on that value.
- **The contract tests before the implementation.** Fixture or mock output. All 21 in
  `test_budget_stop.py` fail on the code at `d3fe926`: 9 on behavior (the question and Fix
  outline routes let `BudgetExceededError` through unhandled; S1's cache key has no output
  cap; a meter built from a ledger near the budget starts at $0, twice; a cut S1 call goes on
  or fails as `stage_failed`, twice; a cut answer is returned; a usage-only cut is accepted), 12 at the missing interface
  (`worst_case`, `spark_worst_case`). Of the 3 replay tests, 1 fails (a capped request gets
  599 from an uncapped recording that fits) and 2 pass by design.
  [`evidence/raw/2026-12-17-step5-contract-tests-unmarked.txt`](evidence/raw/2026-12-17-step5-contract-tests-unmarked.txt);
  [`plan.md`](plan.md), "Contract 2", "Honest limit of these tests before the implementation".

### After the change

Uncommitted on Dec 17, 2026, on top of `1bbfef0`, for Deepak's review. No live call: every run
below had LIVE unset, and `eval/live/ledger.jsonl` has the same sha256 before and after.

- **All contract tests pass, with no xfail mark left from contract 2.** Fixture or mock
  output. `make check`: 828 passed, 405 vitest, ruff, format, eslint, mypy (87 files) and tsc
  clean.
  [`evidence/raw/2026-12-17-step5-impl-make-check.txt`](evidence/raw/2026-12-17-step5-impl-make-check.txt).
- **Mock replay still reproduces both evals with the cap sent.** Fixture or mock output. In a
  fresh copy, `make demo-sheets` and `make eval` exit 0: the part plan reproduced for every
  public figure, the questions reproduced apart from timings.
  [`evidence/raw/2026-12-17-step5-impl-fresh-eval.txt`](evidence/raw/2026-12-17-step5-impl-fresh-eval.txt).
- **The browser checks pass on the mock API.** Fixture or mock output: `plan_e2e`, `fix_e2e`,
  `ask_e2e` and `explore_e2e` each exit 0.
  [`evidence/raw/2026-12-17-step5-impl-plan_e2e.txt`](evidence/raw/2026-12-17-step5-impl-plan_e2e.txt),
  [`fix_e2e`](evidence/raw/2026-12-17-step5-impl-fix_e2e.txt),
  [`ask_e2e`](evidence/raw/2026-12-17-step5-impl-ask_e2e.txt),
  [`explore_e2e`](evidence/raw/2026-12-17-step5-impl-explore_e2e.txt).
- **Doc sweep for "budget" and "spend".** Code inspection, Dec 17, 2026, over `README.md`,
  `PLAN.md`, `RULES.md`, `CLAUDE.md`, `docs/`, `site/`, `eval/**/README.md` and `packet/`
  (raw evidence files left out): 80 hits.
  - Match the code, unchanged: `CLAUDE.md:16` (every call metered), `CLAUDE.md:104`,
    `docs/DEMO.md:134` and `:193` (the tracker's spend command), `PLAN.md:81` (warns at 70 and
    90 percent), `docs/submission/WRITEUP.md:76` ($5.42 over 1,037 logged calls).
  - Another meaning (latency budgets, or "suspended"): `README.md:118`, `RULES.md:28` and
    `:40`, `site/index.html:187`, `site/assets/sheet.js:81`, `docs/review/TRIAGE.md:30`,
    `docs/review/JUDGE.md:107`, `:108`, `:204`, `:254`.
  - Dated review text about spend figures, true when written, unchanged:
    `docs/review/JUDGE.md:151` and `:200`.
  - Fixed in this commit: `docs/SECURITY.md:38-43` (rewritten), `packet/REQUIREMENTS-MATRIX.md`
    rows 20 and 23 (rewritten) and its Phase 2 finding and section 4 (dated notes),
    `packet/gates.md:14-16` and `packet/action-surface-map.md:30-32` (drafts, rewritten, with
    the moved `live.py` lines), `docs/review/QA.md` F10, F10e, F39 bullet and F39 row (dated
    notes), `docs/review/TRIAGE.md` F05 and F39 rows (dated notes).
  - `packet/plan.md` and `packet/evidence.md` describe the code before and after the change by
    design; Contract 2 now says its line numbers are for `d3fe926`.
- **Not checked.** No live call was made, so the budget stop, the output cap and the cut checks
  have not met the real API. The real API's cut signal is assumed ("length"; [`plan.md`](plan.md),
  "A response cut at the output cap").

## Code change 3: the permission allowlist

Contract and tests: [`plan.md`](plan.md), "Contract 3". Decisions: `TRACKER.html`, Dec 17,
2026 (Deepak's Phase 1 and Phase 2 answers on the allowlist).

### Before the change

- **Nothing checks what a live call is.** Code inspection, Dec 17, 2026, at `a0fc964`:
  `LiveCaller._admit` (`services/api/app/meta/live.py:227-243`) checks the recorder, `LIVE=1`,
  the call cap and the budget, never the caller, the model or the endpoint. The only model rule
  is the Contributor refusal in config (`services/api/app/config.py:166-175`).
- **The code already keeps to the planned table.** Fixture or mock output: every product call
  site sends one of the five product pairs, every row goes ahead, and live calls happen only in
  `live_client.py` and the four dev tools (15 tests pass at `a0fc964`).
- **The contract tests before the implementation.** Fixture or mock output: 9 of 24 fail at
  `a0fc964`, 1 at the missing interface and 8 on behavior. The 500 and its generic body
  already hold there; the request is still sent.
  [`evidence/raw/2026-12-17-step6-contract-tests-unmarked.txt`](evidence/raw/2026-12-17-step6-contract-tests-unmarked.txt).

### After the change

Uncommitted on Dec 17, 2026, on top of `5a44735`, for Deepak's review. No live call: every run
below had LIVE unset, and `eval/live/ledger.jsonl` has the same sha256 before and after
(`42c043da250b73f9e128a237337dc455d0382a9f9314ddb300658ad4fd2b6971`).

- **All contract tests pass, with no xfail mark left from contract 3.** Fixture or mock
  output. `make check`: 854 passed (828 before, plus the 26 in `tests/test_allowlist.py`), 405
  vitest, ruff, format, eslint, mypy (88 files) and tsc clean. The fresh-copy eval and the e2e
  runs below were made before the two direct-call tests were added; no file under
  `services/api/app/` changed after them.
  [`evidence/raw/2026-12-17-step6-impl-make-check.txt`](evidence/raw/2026-12-17-step6-impl-make-check.txt).
- **Mock replay still reproduces both evals through the table.** Fixture or mock output. In a
  fresh copy, `make demo-sheets` and `make eval` exit 0: the part plan reproduced for every
  public figure, the questions reproduced apart from timings.
  [`evidence/raw/2026-12-17-step6-impl-fresh-eval.txt`](evidence/raw/2026-12-17-step6-impl-fresh-eval.txt).
- **The browser checks pass on the mock API.** Fixture or mock output: `plan_e2e`, `fix_e2e`,
  `ask_e2e` and `explore_e2e` each exit 0. The two `"failed": 1` counts in `explore_e2e` are
  its planned network-failure loads, as in step 5.
  [`evidence/raw/2026-12-17-step6-impl-plan_e2e.txt`](evidence/raw/2026-12-17-step6-impl-plan_e2e.txt),
  [`fix_e2e`](evidence/raw/2026-12-17-step6-impl-fix_e2e.txt),
  [`ask_e2e`](evidence/raw/2026-12-17-step6-impl-ask_e2e.txt),
  [`explore_e2e`](evidence/raw/2026-12-17-step6-impl-explore_e2e.txt).
- **The static test catches direct calls to the Meta API.** Fixture or mock output, Dec 17,
  2026. Two temporary modules were added and removed. With a host string, one way in and the
  new test both fail. With none (base constant, alias, attribute, `urllib`, `requests`), one way
  in passes and the new test fails with 6 findings. After removal, all 26 allowlist tests pass.
  [`evidence/raw/2026-12-17-step6-direct-call-check.txt`](evidence/raw/2026-12-17-step6-direct-call-check.txt).
- **Direct callers outside the gate.** Code inspection, Dec 17, 2026: four pre-event spike
  files (`spikes/meta_common.py`, `spark_spike.py`, `sam_spike.py`, `voice_spike.py`, Oct 24,
  2026) call the Meta API with their own httpx client. Stated as a gap in
  `action-surface-map.md`; row 21 reads "met for calls through the live client".
- **Doc sweep for "allowlist" and "permission".** Code inspection, Dec 17, 2026, over
  `README.md`, `PLAN.md`, `RULES.md`, `CLAUDE.md`, `docs/` and `packet/`. Fixed in this
  commit: `packet/action-surface-map.md` (draft: the gate column, the dev tools paragraph, a
  must-never row, moved `live.py` and `cost.py` lines), `packet/gates.md` (draft: a gate row,
  moved lines), `packet/REQUIREMENTS-MATRIX.md` row 21 (rewritten, status partial to "met
  for calls through the live client") and its section 2 gap (dated note), the budget row's moved lines, `docs/SECURITY.md`
  (a bullet under known gaps). Another meaning, unchanged: `docs/SECURITY.md:225` (WebKit
  permission grants), `PLAN.md:143` (camera and mic permission), `docs/PRIVACY.md:19`
  (Contributor terms).
- **Contracts 1 and 2 kept as written.** Code inspection, Dec 17, 2026, section by section with
  `difflib` (Deepak's request). Contract 1 against `88b7173`: 127 lines then, 203 now; 7 lines
  differ, all rewritten in `e69b2de`, the option A amendment approved before the
  implementation (the "Tests (15)" heading and the "Known consequences" paragraph); no later
  commit removes a line. Contract 2 is not in `88b7173`; against `1bbfef0`, where it was first
  committed: 281 lines then, 301 now, 0 removed, 20 added.
- **Not checked.** No live call was made, so the table has not met the real API.

## Step 7: `make final-verify` from a fresh clone

Uncommitted on Dec 17, 2026, on top of `0cef1f3`, for Deepak's review. Fixture or mock output;
no live call.

- **How it ran.** `git clone --branch final/info7375` of the local repository into
  `/tmp/tt-final-verify` (commit `0cef1f3`), the uncommitted step 7 files copied in, then
  `uv sync --frozen` and `npm ci --offline`. No `data/`, no `services/api/.env`. Then
  `make final-verify`. The logs are named `0cef1f3-dirty` because the step 7 files were not
  committed yet.
- **Summary** ([`evidence/raw/2026-12-17-0cef1f3-dirty-final-verify-summary.txt`](evidence/raw/2026-12-17-0cef1f3-dirty-final-verify-summary.txt)):
  `make check` pass (854 passed, 405 vitest, lint and types clean); `make eval` pass, after it
  ran `make demo-sheets` itself, both replays reproduced; `plan_e2e`, `fix_e2e`, `ask_e2e` and
  `explore_e2e` pass; the course packet validator FAIL; the link checker pass (58 links in 7
  files, 0 broken). `make final-verify` exited non-zero.
- **The validator's failure is expected and real.** It reports `brief`, `data-boundary`,
  `pre-mortem`, `audit-note` and `transfer-reflection` missing. Those documents are not
  written yet, and no placeholder was made. `artifact.md` passes its length check with the
  final-verify spec only; the rest of it comes in Phase 6.
### Defect found and fixed in step 7

`make eval` exited 0 when a replay suite did not run. At `0cef1f3`, `eval/run.py` failed only on
a changed result: `sys.exit(1 if any("CHANGED" in s for _, _, s in rows) else 0)` (`:104`),
while `questions()` (`:70`) returned "did not run: ..." (`:77`) when the question eval stopped,
for example on a fresh clone with no demo sheets in `data/` (the eval's own message ends "Run
make demo-sheets."). The table then said "did not run" and the command still passed. Evidence
class: code inspection, Dec 17, 2026.

Fixed in step 7: `failed()` (`eval/run.py:112-114`) counts a row that starts with "CHANGED" or
"did not run", and `main()` exits 1 on it (`:130`). `questions()` (`:83`) runs
`make demo-sheets` once when the eval stops for missing sheets (`:88-91`), and says so. Tests:
`scripts/test_final_verify.py`, class `MakeEval`. In the fresh clone, `make eval` ran
demo-sheets itself and passed
([`evidence/raw/2026-12-17-0cef1f3-dirty-final-verify-make-eval.txt`](evidence/raw/2026-12-17-0cef1f3-dirty-final-verify-make-eval.txt)).

- **Script tests.** `python3 -m unittest` over the hook's list: 103 tests OK (91 before, plus
  the 12 in `scripts/test_final_verify.py`). One of them found a bug in the link checker
  before the run (a same-file anchor was compared through an unresolved path), fixed.
- **The four Meta API spike scripts stay as a stated gap** (Deepak, Dec 17, 2026): documented in
  [`../spikes/README.md`](../spikes/README.md) and `action-surface-map.md`, with file:line for
  every runner that does not run them. Code inspection, Dec 17, 2026. The repository shows
  them written on Oct 24, 2026, and the Gate A latency numbers of Oct 29 measured through
  `app/meta/latency_spike.py`, not by these scripts (`spikes/muse-spark.md:34`,
  `spikes/muse-voice.md:36`, `spikes/sam.md:77`).
- **Phase 10.** `make final-verify` must run again on a clean committed tree after the last
  commit. The packet cites only logs named with a clean hash; the `-dirty` logs above are the
  step 7 review run (Deepak, Dec 17, 2026).

## Held-out set: what the deterministic cases can show

Added Dec 17, 2026, at Deepak's request. The deterministic held-out cases
(`eval/heldout/deterministic-cases.md`) were written by Claude Code
after the implementation, from its reading of the code. They are frozen before they run. So
they show that the code matches that reading. They are not independent validation. Deepak's
model questions are the independent part of the held-out set.

Added Dec 18, 2026, at Deepak's request (tracker revs 547 and 551). Held-out question H5 asks which
chamber the semilunar valves connect to the aortic arch, with expected label `figure`. The
published heart sheet gives this as a line, "semilunar valves", between left ventricle (r14) and
aortic arch (r10), sent to Spark in the prompt (`services/api/app/ask.py:247-250`). r14's teacher
description also mentions the aortic arch: "The left ventricle pumps blood out to the whole body
through the aortic arch." So `teacher_description` is a defensible label for H5 too. The primary
score stays strict: only `figure` counts (code inspection of
`fixtures/qa/heart_v4_regions.json`, byte-identical to the published heart, version 4).

## Held-out set: deterministic results

Added Dec 18, 2026. Fixture or mock output: run by Claude Code on Dec 18, 2026, at the freeze
commit `f1e4c39`, after preflight passed its git clean check at that commit (CI and push failed,
accepted until Phase 11). Mock Meta client; the tests' network guard saw no outbound attempt.

**54 of 56 matched; 2 mismatches were wrong expectations by Claude Code.**

| Group | Cases | Matched |
|---|---|---|
| S0 upload checks | 13 | 13 (counted from the rerun; see below) |
| Tactile rules, with Deepak's D1 to D5 | 14 | 14 |
| Publish and check refusals | 8 | 6 |
| Local intent parser | 11 | 11 |
| Answer guard | 10 | 10 |

- **H-S0-11 and H-S0-13, first run: invalid: harness error (429 rate_limited, the app's 10
  uploads a minute limit in middleware.py).** Not a pass or a fail. The first run sent all 12
  S0 uploads through one app; the 11th and 12th got 429 `rate_limited`
  (`services/api/app/middleware.py:131`, `:184`). The rerun, one fresh app per upload, counts
  (Deepak's decision, tracker rev 552): all 13 S0 cases matched. The rate limit is real system
  behavior that the harness tripped.
- **H-PB-4: a mismatch caused by Claude Code's expectation.** The system was correct on the
  substance: 422, code `edit_invalid`. The message was "There is no region r99.", not the
  expected "There is no part r99 to check.": the edit check (`services/api/app/figures.py:566-568`,
  message from `services/api/app/pipeline/edits.py:235`) runs before the check binding that
  Claude Code cited (`figures.py:605`). Not a pass.
- **H-PB-8: a mismatch caused by Claude Code's expectation.** The system was correct on the
  substance: in the published `regions.json` r1 is not touchable and r3 is. The publish
  returned 201, not the expected 200: a publish that creates a version returns 201
  (`services/api/app/routes/figures.py:157-160`). Not a pass.
- Deepak will confirm both readings against those lines himself (tracker rev 553).

Expectations written by Claude Code from its reading of the code were wrong in 2 of 56 cases,
which is why these cases are not independent validation.

Inputs that differ from the case text: H-S0-2 used a HEIC made from `fixtures/heart.png` with
macOS `sips` (`eval/heldout/heart.heic`), not a photo from an iPhone. H-PB-8 says "another
part"; the runner checked r3, a leaf part of the synthetic figure.

The runners were written by Claude Code after the freeze commit; the freeze covers the cases
and expectations, not the runners. For the first run the intent test sat in
`apps/web/src/explore/` for the run only and was removed after. The runners as committed
(`eval/heldout/run_deterministic.py`, `eval/heldout/intents.heldout.test.ts`, `make heldout`)
reproduced the counted result on Dec 18, 2026: the same 54 matches and the same 2 mismatches.

Raw output, `packet/evidence/raw/`:
`2026-12-18-f1e4c39-heldout-deterministic-run1-api.jsonl` (first run, API cases),
`2026-12-18-f1e4c39-heldout-deterministic-run1-intents.jsonl` (first run, intent cases),
`2026-12-18-f1e4c39-heldout-deterministic-run2-s0.jsonl` (the S0 rerun) and
`2026-12-18-f1e4c39-preflight.txt`.

## Held-out set: live model questions

Added Dec 18, 2026. Live model output, recorded Dec 18, 2026 (01:30 to 01:32 UTC on Dec 19),
`muse-spark-1.3`, run by Claude Code with Deepak's approval (tracker revs 550 and 555). The 15
frozen questions (`eval/heldout/model-questions.md`) went one at a time through `POST /api/ask`
on the real app, so the permission allowlist, the budget stop and the ledger applied. Touch
context as frozen: typed, no current part, no recent parts; published version 4 of each sheet.
App code at `f1e4c39`; the runner, `eval/heldout/run_live.py`, was written after the freeze and
was not committed yet when it ran.

- **Key check.** The first call, H1, returned 200 with source `figure` and one ledger line,
  $0.0090075. The key works.
- **Ledger.** Before: 1,038 lines, $5.416195 spent, sha256 `42c043da…`. After: 1,053 lines,
  $5.533716 spent, sha256 `8e60854b…`. 15 new lines, all `ask`, `muse-spark-1.3`, cache miss,
  status 200; $0.117521 in all (approved: about $0.11, at most $0.22).
- **Primary** (the answer source equals Deepak's expected label): 15 of 15. Figure and
  teacher_description questions (H1 to B5): 10 of 10. Off-figure questions (H6 to B7): 5 of 5.
- **Secondary** (H1 to B5: the cited ids include the expected ids, and no id is outside the
  figure): 9 of 10. B4 missed: Spark cited no part. Its answer names the olfactory bulb, which
  is not a part of the brain sheet but a label waiting for the teacher (`needs_teacher`), so
  it has no id to cite. No cited id was outside its figure.
- **Sent to the teacher (off_figure or unsure), H6 to B7:** 5 of 5, all `off_figure`.
- **Content:** Deepak marks each spoken answer correct or incorrect himself (human
  observation). Not marked yet.

Reported separately, with no combined score, as the frozen rule says. The spoken answers, with
Spark's own text before code's last word, are in
`packet/evidence/raw/2026-12-18-f1e4c39-heldout-live-answers.jsonl`; the scores in
`2026-12-18-f1e4c39-heldout-live-score.txt`; the 15 recordings in
`fixtures/recorded/heldout_ask_*.json`.

## Preflight and the ledger count

Added Dec 17, 2026, at Deepak's request.

- **What preflight without `--live` shows (code inspection).** It checks only that the key file
  exists: `services/api/.env` has a non-empty `MODEL_API_KEY` line and is git-ignored
  (`scripts/preflight.py:6-7`, `:138-139`). It makes no Meta call, so it does not show that the key
  works. The held-out live run is what confirms the key works.
- **Ledger lines and live calls (code inspection).** `eval/live/ledger.jsonl` has 1,038 lines;
  preflight reports 1037 live calls because line 5 is a cache hit (Oct 28, `sam-3.1`), which
  `read_ledger` does not count as a call (`scripts/tracker.py:462-463`).

## The answer path: cited part ids

Added Dec 17, 2026, at Deepak's request. A finding, not fixed.

- **Finding (code inspection).** A cited part id that is not in the figure is dropped silently
  in `final()` (`services/api/app/ask.py:270-272`). Nothing is logged. The answer text is still
  spoken and the source is unchanged. The one exception: a `teacher_description` answer left with
  no described part becomes `unsure` (`:273-275`). The spoken text is not checked against part
  names.
- **The control that works (code inspection).** The strict answer schema lists the figure's part
  ids for `cited_part_ids` (`ask.py:68`) and its described parts for `described_part_id`
  (`:86`), and the live client sends it with `strict: true`
  (`services/api/app/meta/live_client.py:405`). The schema and `final()` are built from the same
  figure in the same call (`ask.py:367-372`).
- **What the recordings show (live model output, recorded Nov 3, 2026).** The 73 recorded live
  answers (`fixtures/recorded/qa7_ask_*.json`, `muse-spark-1.3`) were all sent with the id enum
  and `strict: true`, and none cited an id outside the figure. Counted by a scan in this session
  (Dec 17, 2026); an earlier scan read the wrong enum and was discarded.
- **What this does not show.** The 73 recordings are not all 489 live answer calls in the
  ledger (`eval/live/ledger.jsonl`, caller `ask`, model `muse-spark-1.3`, Oct 30 to Nov 4); the
  rest were not recorded in full, and no other file in the repo holds their replies. 242 of the
  489 are dated before commit `4d32e47` (Oct 30, 22:03 UTC), which added the id enum; before it,
  `cited_part_ids` was any string. Whether any of those 242 cited an id outside the figure is
  not known. That the Model API holds strict decoding on every
  call rests on its documentation, quoted at `ask.py:59-63`.
