DRAFT, not final

# Audit note

INFO 7375 final project packet, document 9 of 10. It describes branch `final/info7375`.
Structure drafted by Claude Code on Dec 18, 2026. The predictions were filled in on Dec 19,
2026 and committed before the review runs (Phase 7). Every section marked "Deepak's words" is
his to write.

Related: [evidence.md](evidence.md), [pre-mortem.md](pre-mortem.md), [gates.md](gates.md),
[transfer-reflection.md](transfer-reflection.md).

## Earlier reviews

`docs/review/JUDGE.md` and `docs/review/QA.md` (added Nov 3, 2026, `42380a1`, "Two reviewers
with fresh context") were written by fresh-context AI agents, not people. `docs/review/TRIAGE.md`,
added in the same commit, is the main Claude Code session's triage of those two reviews, with
Deepak's calls in it (for example `docs/review/TRIAGE.md:38`), edited again on Nov 4 (`fe946ca`).
No predictions were recorded before the reviews.

On Dec 19, 2026, before Deepak's predictions were committed (`f6a5a65`, 15:17 ET), Claude Code
ran fresh-context subagents that checked the claims of the packet documents against the files;
their corrections landed in `2dabd05` to `a7d0ad7` (14:00 to 14:19 ET). They were claim checks
of Claude Code's own drafts, not the Phase 7 review, and no predictions preceded them (review
finding F20, which Deepak judged "Genuine", tracker rev 641).

## Predictions before the critique (Deepak's words, committed before the review runs)

Asked on Dec 19, 2026 for three findings he expects a reviewer to raise, each with its
location and his reason. His answers, verbatim (tracker revs 616 to 618, decisions "INFO 7375:
Phase 7 prediction 1" to "3"):

1. "Skip". Not provided by Deepak.
2. Deepak's answer, verbatim:

   > My prediction for the stale check
   >
   > What will happen:
   >
   > I expect that changing a part after it has been checked will make that check stale. Publishing should be refused with a 409 checks_stale response that identifies the changed part. After the part is checked again, publishing should be allowed and the approval record should be updated.
   >
   > What will catch it:
   >
   > The stale-check validation should compare the current edit state with the state associated with the previous check. A mismatch should prevent publication until the affected part is addressed.
   >
   > What would prove me wrong:
   >
   > It would prove my prediction wrong if publishing succeeded while relying on the old check, or if the system failed to identify the changed part and allowed an outdated approval to stand.
   >
   > One thing I'm not sure about:
   >
   > I am not completely sure whether the 409 response will identify only the changed part or also include related parts. I expect it to identify only the part that actually changed. A response listing unrelated unchanged parts would contradict that prediction.

   This text is word for word his controlled-failure prediction of Dec 18 in
   [pre-mortem.md](pre-mortem.md) (tracker rev 575). Asked whether to keep it as prediction 2,
   he answered "Keep it as given".
3. "No prediction".

## Reviewer findings and Deepak's verdicts

(empty until the review runs: each finding with file and line, the located evidence, and
Deepak's verdict in his words: genuine (revised, with the commit), false positive (defended,
with the evidence), or unresolved limit.)

## Predictions compared with the findings

(empty until the review runs)

## Failed cases

- Held-out: 2 of 56 deterministic expectations, written by Claude Code, were wrong (H-PB-4,
  H-PB-8; [evidence.md](evidence.md)).
- Held-out live: secondary score 9 of 10; B4 cited no part ([evidence.md](evidence.md)).
- Gate B failed its target ([pre-mortem.md](pre-mortem.md)).

## Gap Account (Deepak's words)

One issue the review did not settle, what evidence or expertise could settle it, and who stays
accountable.

(empty)

## Sign-off

What Deepak checked, and how (Deepak's words):

(empty)

Not checked. Deepak's candidates (tracker rev 580), each checked against the evidence by Claude
Code on Dec 18, 2026, for Deepak's approval:

| Candidate | What the evidence shows | Status |
|---|---|---|
| The real API's signal for a response cut at the output cap | No recording or document shows what a cut response reports; the tests use recorded responses edited to report the cut (`packet/plan.md`, contract 2, "A response cut at the output cap") | not checked |
| Phone latency | The latency film was cut; no iPhone numbers (`eval/gate-b/RESULTS.md`) | not checked |
| Touch accuracy since November 4 | No touch test after `eval/gate-b/touch-test-2026-11-04T19-54-20-482Z.json` | not checked |
| Testing with blind users or teachers of students with visual impairments | No session (`README.md`, Limitations) | not checked |
| VoiceOver on the iPhone | "Steps 2 and 3 need VoiceOver or NVDA and a person: d7-2." (`eval/a11y.md:41`); no result recorded | not checked |
| Hold-to-ask on the iPhone after the CSP fix | Passes on Chrome's fake microphone in `explore_e2e`; the tracker issue says "Not checked: hold to ask on the iPhone (WebKit) after the fix" (issue `i-mw2h5wtb9cmw`, closed Dec 17, 2026) | not checked |
| Concurrent pipeline runs | Mock tests cover one figure: a concurrent double submit runs the pipeline once (`services/api/tests/test_api_figures.py:421`) and concurrent publishes and edits take distinct versions (`:632`). Not checked: several figures at once, or live | partly checked |
| Standards compliance reviewed by a certified braille transcriber | No review recorded | not checked |
| The allowlist and budget stop under live conditions | The allowed path ran live on Dec 18, 2026: 15 calls through the permission table and the budget stop, each in the ledger (`evidence.md`, held-out live questions). The refusals (an unlisted call, a call past the budget) are tested on mock and replay only (`services/api/tests/test_allowlist.py`, `test_budget_stop.py`) | allowed path checked live; refusals not checked live |
| Brain replay on Linux | Checked Nov 3, 2026 in a container: it does not replay (`services/api/tests/recorded_png.py:25-31`) | checked: a known failure, not an unchecked item |

What Deepak is not claiming (Deepak's words):

(empty)

Signed or withheld (Deepak's words):

(empty)
