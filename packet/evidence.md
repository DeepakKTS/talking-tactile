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
