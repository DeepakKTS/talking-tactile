# Plan

INFO 7375 final project packet, document 4 of 10. Draft started Dec 17, 2026 on branch
`final/info7375`. This version holds only the contracts written before their implementation.
The steps, dependencies and the plan diagram come in Phase 6.

## Contracts written before the implementation

Each contract below was committed together with its tests, before any implementation code.
The tests are marked `xfail(strict=True)`; the implementation commit removes the mark, so a
test that starts passing early, or never passes, fails the suite.

### Contract 1: the check is bound to what the teacher saw

Tests: [`services/api/tests/test_gate_binding.py`](../services/api/tests/test_gate_binding.py).
Decisions: `TRACKER.html`, Dec 17, 2026, "INFO 7375: code change priority 1, gate binding",
"stale check rule", "merge after check", "seen view", "what counts as approval", "stale check
at publish", "approval records".

**Why.** Today a check is a part id in the edit log, and nothing ever removes it
(`annotations()` in [`services/api/app/pipeline/edits.py`](../services/api/app/pipeline/edits.py)).
Part ids are positions in S2's list (`reconcile.py`, `r{i+1}`). A probe on Dec 17 checked
`r1` on a letter-size job, then made an A4 job of the same figure: `r1`'s outline moved and it
stayed touchable. The published `regions.json` records nothing about what was reviewed.

**Inputs.**

- `PATCH /api/figures/{id}/regions/{rid}` with `{"op": "check", "also": [...], "seen": {...}}`.
  `seen` is required: `edit_version` (the draft's edit version), `regions_sha256` and
  `report_sha256` (the ETags of the exact `regions.json` and `report.json` responses the
  Author page rendered; the server already sends each file's sha256 as its ETag).
- New op `{"op": "uncheck", "also": [...]}`: the teacher withdraws a check (defer).

**Part fingerprint.** One function, `fingerprints(parts)` in a new module
`services/api/app/pipeline/approvals.py`, over plain part records (`PartView`: `id`, `label`,
`description`, `pieces` as polygons in mm, `members`, `parent`). For each part it returns the
sha256 of canonical JSON holding:

- its label and its description;
- the `polygon_mm` of every region piece of that part, sorted;
- the sorted ids of the parts merged into it;
- its parent's id;
- for each child, sorted by id, the child's id and a sha256 of the child's sorted pieces.

Parent and children are in it because what a finger inside the part hears changes when the
nesting changes: Explore takes the smallest region under the finger
(`apps/web/src/explore/regionIndex.ts`, lines 109 and 151), so a part's audible area is its
outline minus its children's. A child's geometry hash is in it because a child's outline fix
moves that area with no change to the parent's own fields. A part swallowed by a new parent
also changes its fingerprint, so its check clears, though its own outline and audible area did
not change. That is deliberately conservative: the teacher looks again. The result does not
depend on the order of the input. Texture, braille and neighbors are not in it: they can
change when another part changes, and the teacher does not approve them part by part.

**Outputs.**

- A check is stored with the fingerprint of each part it names, computed from the draft the
  teacher saw, and with `seen`.
- At render (S5), a part is checked, so `touchable` and `verified_by_teacher`, only when the
  latest check or uncheck naming it is a check, and that check's fingerprint equals the
  part's fingerprint now. Only a check approves. A rename, description, merge, added part or
  accepted Fix outline no longer marks a part verified.
- A check is stale when the latest check or uncheck naming the part is a check and the
  fingerprints differ. This covers a later edit, merge, add or delete that changes the part,
  a pipeline re-run that changes it, and a part id that now names a different part.
- Publish writes `approvals.json` into the published version, next to `regions.json`, and
  lists it with its sha256 like the other files: `figure_id`, `version`, `edit_version`, and
  per approved part `part`, `label`, `fingerprint`, `seen`. `regions.json` schema version 3
  does not change; Explore never reads `approvals.json`.

**Refusals.**

| Case | Answer |
|---|---|
| A check with no `seen` | 422 `invalid_request` |
| A check whose `seen` is not the current draft (edit version, or either sha256) | 409 `view_stale`, nothing stored |
| Publish while any check is stale | 409 `checks_stale`, naming the parts |
| Existing refusals (rule violations, no report, nothing touchable, not ready) | unchanged |

**How the teacher resolves a stale check.** Check again (approve the part as it is now),
delete the part (refuse), or uncheck it (defer: it stays on the sheet, not touchable, and
Explore names it in the intro, as for any unchecked part).

**Tests (15).** In [`services/api/tests/test_gate_binding.py`](../services/api/tests/test_gate_binding.py),
through the API in mock mode on the synthetic figure (10): a check without `seen`; a check on
an outdated view; the normal path, with the approval records in the published version; an
edit after a check; a merge into a checked part; a re-run after a check; uncheck, then
publish; only an explicit check approves; an edit to another part leaves a check standing; a
delete never moves a check to other content (check `r1`, `r3` and `r5`, delete `r2`, which is
`r1`'s child; `r1`'s check clears because its children changed, `r3` and `r5` keep theirs;
the synthetic figure has no `r4`, so `r5` stands in).

In [`services/api/tests/test_fingerprint.py`](../services/api/tests/test_fingerprint.py), unit
tests on part records with no SAM and no pipeline (5): sha256 and independent of input order;
each reviewed field changes the fingerprint; adding a child changes the parent's fingerprint
and not a bystander's; a child's outline fix changes the parent's; a part swallowed by a new
parent changes too, while a new part beside it changes nothing.

**Honest limit of these tests before the implementation.** Run on Dec 17, 2026 with the
xfail mark taken off (the code at `219bf15`). Of the 15 tests:

- **1 fails on behavior as written:** `test_only_an_explicit_check_approves_a_part`. Today a
  description, a rename and a merge make `r3`, `r5` and `r7` touchable with no check.
- **9 fail only at `seen`:** the other 9 API tests stop at their first `check` call with 422
  `check.seen: Extra inputs are not permitted`, because the field does not exist yet. That
  shows the interface is missing, not the behavior.
- **5 fail only at the import:** the unit tests stop at `ModuleNotFoundError: No module named
  'app.pipeline.approvals'`, because the module does not exist yet.
- Of the 9 that stop at `seen`, one was also run with `seen` left out of the request: the
  delete test fails on behavior (after `r2`, its child, is deleted, `r1` stays touchable). Its
  first assertion passes today: a delete does not renumber part ids (`apply_edits` removes
  the part and keeps the others), so no check moves to other content now. That part guards
  the rule after the change. The other 8 were not run that way.
- The re-run case is shown failing on behavior by the Phase 2 probe:
  [`packet/evidence/raw/2026-12-17-phase2-gate-probe.txt`](evidence/raw/2026-12-17-phase2-gate-probe.txt),
  probe B.
- A part id that comes to name a different part (S2 returns its parts in another order after
  a re-run) is not reproduced by any test: the mock replays one fixed order. The fingerprint
  rule covers it by construction, because the check holds the reviewed content, not the id.

**Added parts and a neighbor's outline.** An added part takes only pixels no other part
holds, or nests inside one part (`edits.py` docstring, lines 13 to 15), so an add does not move
a neighbor's pixels as the code stands; when it nests, the parent gains a child, which the
unit test `test_adding_a_child_changes_the_parent_and_not_a_bystander` covers. An accepted
Fix outline runs S3 again, and S3 gives contested pixels to the smaller mask, which can change
a neighbor's polygon; `test_each_reviewed_field_changes_the_fingerprint` shows a change of
pieces changes the fingerprint. No API test builds either case end to end with the mock: it
has no recorded SAM answer for an added part or a new outline on this figure.

**Known consequences, to change in the implementation commit.** The Author page sends `seen`
with each check and offers uncheck. `app/demo_sheets.py` replays its edits with the checks
last, so the published sheets keep the same touchable parts and the recorded question answers
still match. The e2e scripts `fix_e2e.py` and `plan_e2e.py` gain a check step after the Fix
outline and the merge. Existing tests that check parts send `seen`. The test that lists a
published version's files gains `approvals.json`.

**Not covered.** The check binds a part to its fingerprint, not to the teacher's identity:
there are no accounts (`PLAN.md` section 10). Nothing proves a person looked at the screen;
the record proves which draft the page had loaded when the check was sent.
