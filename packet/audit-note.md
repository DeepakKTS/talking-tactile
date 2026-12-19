# Audit note

INFO 7375 final project packet, document 9 of 10. It describes branch `final/info7375`.
Structure drafted by Claude Code on Dec 18, 2026. The predictions were filled in on Dec 19,
2026 and committed before the review ran (Phase 7, `f6a5a65`). The rest was written by Claude
Code on Dec 19, 2026 from Deepak's answers, each recorded verbatim in `TRACKER.html` first.
Where he answered "Skip", the place says "Not provided by Deepak".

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

The review ran on Dec 19, 2026, after the predictions were committed (`f6a5a65`): a Claude Code
subagent with fresh context and only the prompt in
[`drafts/reviewer-prompt.md`](drafts/reviewer-prompt.md), read-only, on a clean clone of
`f6a5a65`. Its report, verbatim:
[`evidence/raw/2026-12-19-f6a5a65-fresh-context-review.md`](evidence/raw/2026-12-19-f6a5a65-fresh-context-review.md).
By its own account it also used `cat`, `sed`, `wc`, `awk` and one `python3 -c "print(1)"`,
which the prompt did not list; the clone was clean after it (`git status` empty).

For each finding Claude Code opened the cited lines, then showed Deepak the finding, what the
files show and what had changed since `f6a5a65`, one finding at a time. His verdicts are his
answers, verbatim (tracker revs 622 to 646). He chose an option each time and gave no reasons.

| Finding (reviewer's severity) | Located by Claude Code, Dec 19 | Deepak's verdict | What was done |
|---|---|---|---|
| F1 (blocking): data-boundary.md and transfer-reflection.md never committed; artifact.md says all ten exist | true at `f6a5a65` | "False positive" | Both were committed while finishing the packet: `40f51f9`, `f0faa52` |
| F2 (blocking): no FRICTIONAL.md | true at `f6a5a65` | "False positive" | FRICTIONAL.md committed with no entries, as Deepak chose: `a9fa7a0` |
| F3 (blocking): no recording metadata; the hackathon video predates the Dec 17 gate | true at `f6a5a65`; the file is dated Nov 4, 2026 | "False positive" | README recording section filled from his answers: `2c0b9f8`. The recording is the Nov 4 file, so it cannot show the Dec 17 gate binding |
| F4 (blocking): pre-mortem result, recovery and review empty | true at `f6a5a65`; the raw run 2 file supports trigger, catch and recovery | "Genuine" | Recovery review added from his answer (rev 610): `119abfa` |
| F5 (blocking): sign-off, Gap Account and verdicts empty | true at `f6a5a65` | "Genuine" | Filled below from his answers, in the commit after ``c157f2f`` |
| F6 (blocking): no driver's seat, no ship / narrow / defer / stop | true at `f6a5a65` | "Genuine" | transfer-reflection.md from his answers: `f0faa52` |
| F7 (blocking): the README clones main, which lacks the work; no tag info7375-final | true on Dec 19 | "Genuine" | Phase 11, after Deepak's "publish": merge to main and tag |
| F8 (blocking): STRANGER-RUN.md holds no run | true at `f6a5a65` | "False positive" | Record 2 committed: `59aacbe`; record 1 not done by Deepak: `c157f2f` |
| F9 (should fix): no make final-verify log at a committed hash | true at `f6a5a65` | "Genuine" | Record 2 ran it at `4dc30bb` (`59aacbe`); Phase 10 runs it on the clean final tree |
| F10 (should fix): the table does not stop the question path calling SAM | true: `live_client.py:318` sends caller "s2" | "Genuine" | Claim corrected, not fixed in code: `c81a4e4`; matrix rows in the requirements-matrix commit after this document's |
| F11 (should fix): the prediction came after the check was built; the trigger cannot test the "not sure" point | true: `88b7173` and `d3fe926` (Dec 17) before `83703b2` (Dec 18); only r14 checked | "Genuine" | Stated under the prediction: `7a746f6` |
| F12 (should fix): held-out questions reuse the development sheets, some near-copies | true: H3/h15, B3/b44, B1/b38 | "False positive" | No change |
| F13 (should fix): no named set of five deliberate failure cases | true at `f6a5a65` | "Genuine" | evidence.md "Deliberate failure cases": `e7e2067` |
| F14 (should fix): evidence.md header contradicts its body; README states H-PB readings as settled | true at `f6a5a65` | "Genuine" | Header rewritten and his H-PB answers added: `e7e2067` |
| F15 (should fix): Gate B labeled as Deepak's touches with no record; the suspect scale flag left out | true at `f6a5a65` | "Genuine" | His answer (rev 603) and the flag added: `207d255` |
| F16 (should fix): the requirements matrix is out of date | true at `f6a5a65` | "Genuine" | Every row of A to J updated, in the requirements-matrix commit after this document's |
| F17 (should fix): README links plan.md for a loop mapping plan.md lacks | true | "Genuine" | README points to the matrix's section L: `40c770b` |
| F18 (should fix): no make check raw log at or after the later test files | true at `f6a5a65` | "Genuine" | Record 2's make check log at `4dc30bb` (`59aacbe`); Phase 10 saves one at the final hash |
| F19 (should fix): no file says who wrote the contracts and tests | true | "Genuine" | His answer (revs 647, 648) in plan.md and SOURCES.md: `1da35e7` |
| F20 (should fix): one prediction, not a reviewer finding; the Dec 19 claim checks ran before the predictions | true | "Genuine" | "Earlier reviews" names the claim checks: `a16a41b` |
| F21 (minor): pre-mortem header contradicts its filled prediction | true at `f6a5a65` | "Genuine" | Header rewritten: `119abfa` |
| F22 (minor): brief.md says the "Not for" list is from the course prompt | true: it is from Deepak's Dec 17 working prompt | "Genuine" | Source renamed: `0d84e3e` |
| F23 (minor): README overstates "only" and "never" | true | "Genuine" | Reworded: `85d52e6` |
| F24 (minor): three drifted line citations | true | "Genuine" | Corrected: `7877f72` |
| F25 (minor): a date after its commit; versions with no raw file; question text kept with META_RECORD | true | "Genuine" | Fixed, with a toolchain raw log: `09119f7` |

## Predictions compared with the findings

- Prediction 1: "Skip". Nothing to compare.
- Prediction 2, Deepak's stale-check prediction, is about the controlled failure, not about a
  finding. The review found the trigger, the catch and the recovery supported by the raw run 2
  file (F4), and found that the prediction was written after the check was built and that the
  trigger cannot test the point he was not sure about (F11).
- Prediction 3: "No prediction".
- None of the 25 findings was predicted.

## Failed cases

- Held-out: 2 of 56 deterministic expectations, written by Claude Code, were wrong (H-PB-4,
  H-PB-8; [evidence.md](evidence.md)).
- Held-out live: secondary score 9 of 10; B4 cited no part ([evidence.md](evidence.md)).
- Gate B failed its target ([pre-mortem.md](pre-mortem.md)).
- Record 2 from a fresh clone, Dec 19, 2026: three README gaps in the mock-mode steps, now fixed
  ([STRANGER-RUN.md](../STRANGER-RUN.md), record 2).
- The review's F10: a permission claim the code does not meet, corrected in the packet, not in
  code ([action-surface-map.md](action-surface-map.md), "Must never").

## Gap Account (Deepak's words)

One issue the review did not settle, what evidence or expertise could settle it, and who stays
accountable.

Not provided by Deepak (asked on Dec 19, 2026 for the issue, he answered "Skip", tracker rev
649; the two questions that follow from it were not asked).

## Sign-off

What Deepak checked, and how. Asked on Dec 19, 2026, he chose "What's on record" (tracker rev
650), the list shown with the question:

- he read all eight packet documents he was asked about: gates.md, action-surface-map.md,
  data-boundary.md, brief.md, plan.md, evidence.md, artifact.md, pre-mortem.md (rev 615);
- he accepted the recovery after reading the three raw lines (rev 610);
- he confirmed H-PB-4 against the code (rev 611);
- he answered on H-PB-8 (rev 613) and on B5 against the image (rev 614);
- he gave a verdict on each of the 25 review findings (revs 622 to 646).

He read the eight documents before Dec 19, 15:17 ET, when his predictions were committed
(`f6a5a65`). Each of the eight changed after that, from his answers and the review
(`git log f6a5a65..HEAD -- packet/`); he was not asked to read them again. After the answer
above, he was shown `FRICTIONAL.md` in full and answered "Commit as shown" (rev 663).

Not checked by Deepak: the documents he was not asked whether he read: `README.md`,
`SOURCES.md`, `STRANGER-RUN.md`, `packet/REQUIREMENTS-MATRIX.md`,
`packet/audit-note.md` and `packet/transfer-reflection.md`. Also not done by him: record 1 of
`STRANGER-RUN.md` (rev 654), and the timestamps of the loop, tools and gate in the recording
(not provided, rev 609).

Not checked. Deepak's candidates (tracker rev 580), each checked against the evidence by Claude
Code on Dec 18, 2026, and approved by Deepak as his "Not checked" entries on Dec 19, 2026
("Approve as listed", rev 651):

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

Not provided by Deepak (he answered "Skip", tracker rev 652).

Signed or withheld (Deepak's words):

"Sign" (Deepak, Dec 19, 2026, tracker rev 653).
