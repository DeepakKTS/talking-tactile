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
