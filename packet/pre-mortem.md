DRAFT, not final

# Pre-mortem

What this is: the prediction made before the controlled failure was triggered, the trigger, its
result and the recovery review, plus the risks written down before the build. It describes
branch `final/info7375`. Structure drafted by Claude Code on Dec 18, 2026. Every sentence marked
"Deepak's words" is his, written by him; none is filled in yet.

Related: [plan.md](plan.md) (contract 1, the check bound to what the teacher saw),
[gates.md](gates.md), [evidence.md](evidence.md).

## The controlled failure

### Scenario

A teacher checks a part, then changes that part's outline through a real edit (Fix outline,
accepted). Then the teacher publishes. Afterwards the teacher recovers by checking the part again
and publishing.

On the heart (`fixtures/heart.png`), the part is the left ventricle. The edit is the Fix outline
of the left ventricle with the recorded points of the live run of Oct 30, 2026 (the same points
`services/api/tests/test_e2e_heart_replay.py` replays).

### Trigger

- Command: `make controlled-failure` (script `eval/failure/stale_check.py`).
- Offline and $0: the mock Meta client answers from `fixtures/recorded/`. The script installs the
  tests' network guard and compares the live ledger before and after.
- The script was written on Dec 18, 2026, before the prediction below was committed, and was not
  run before that commit.

### Prediction (Deepak's words, committed alone before the trigger)

Deepak, Dec 18, 2026, verbatim (tracker rev 575).

**What will happen:**

I expect that changing a part after it has been checked will make that check stale. Publishing should be refused with a 409 `checks_stale` response that identifies the changed part. After the part is checked again, publishing should be allowed and the approval record should be updated.

**What will catch it:**

The stale-check validation should compare the current edit state with the state associated with the previous check. A mismatch should prevent publication until the affected part is addressed.

**What would prove me wrong:**

It would prove my prediction wrong if publishing succeeded while relying on the old check, or if the system failed to identify the changed part and allowed an outdated approval to stand.

**One thing I'm not sure about:**

I am not completely sure whether the 409 response will identify only the changed part or also include related parts. I expect it to identify only the part that actually changed. A response listing unrelated unchanged parts would contradict that prediction.

### Result

(empty until the trigger runs: the raw output path, each step's status and code, and the file
and line of the check that caught it.)

### Recovery and review

(empty until the trigger runs: the recovery steps and their output.)

Deepak's review, in his words (what he checked, and whether he accepts it):

(empty)

## The uncontrolled failure: Gate B on the iPhone

Evidence class: human observation (Deepak's touches, Nov 4, 2026) and the measured file.

| | |
|---|---|
| Prediction | Target mean fingertip error 4 mm or less, p95 8 mm or less (`eval/gate-b/RESULTS.md`) |
| Observed | 45 touches: mean 7.93 mm, median 4.0 mm, p95 25.77 mm, max 77.96 mm. Fail (`eval/gate-b/RESULTS.md`, from `eval/gate-b/touch-test-2026-11-04T19-54-20-482Z.json`, commit `c54e789`) |
| Gap | Target 9 had a mean of 27.41 mm over five touches, including the first touch at 77.96 mm (`eval/gate-b/RESULTS.md`) |
| Recovery | Not recovered. The README names the next fix: snap each tapped corner to its printed L mark (draft pull request 3, not built) (`README.md`, Limitations) |
| Why not recovered yet | (empty: Deepak's words) |

## Risks written before the build

`PLAN.md` section 15, "Risks", is in the repo's first commit (`8cf10c9`, Oct 24, 2026, 01:43
-0400, "Add the planning kit as it arrived"). Its rows are unchanged since then (`git log -L` on
those lines shows only that commit). That commit came before any product code: the tracking spike
started at 02:45 (`d62973e`), the cost meter at 13:31 (`9eab058`) and the hand tracker worker at
16:47 (`d7a609a`), all on Oct 24.

| Risk as written on Oct 24 | What happened | Evidence |
|---|---|---|
| No blind tester in time | No tester session or expert review | `README.md`, Limitations |
| SAM weak on thin line art | Concept prompts found the whole heart and none of its parts (Oct 29) | `PLAN.md` section 17; `spikes/sam.md` |
| Fingertip error too high | Gate B failed (above) | `eval/gate-b/RESULTS.md` |
| API latency | Release to first spoken word p50 5.0 s on a Mac, against a 2.0 s budget | `README.md`, Limitations; `eval/qa/VOICE.md` |
| Hand made sheet quality | not assessed in this draft | |
| Credits | $5.533716 spent over the live ledger (tracker rev 557) | `eval/live/ledger.jsonl`; `python3 scripts/tracker.py spend` |
| Scope creep | not assessed in this draft | |
| Official rules conflict | not assessed in this draft | |
