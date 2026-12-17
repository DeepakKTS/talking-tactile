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
- Option A (decided Dec 17, 2026, see below): a part with a fresh check is touchable only when
  every drawn child of it is touchable too, all the way down.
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
| A check that carries its own `fingerprints` (only the server sets them) | 422 `invalid_request` |
| A check sent while the latest edit is still being applied | 409 `not_ready` |
| A check whose `seen` is not the current draft (edit version, or either sha256) | 409 `view_stale`, nothing stored |
| Publish while any check is stale | 409 `checks_stale`, naming the parts |
| Existing refusals (rule violations, no report, nothing touchable, not ready) | unchanged |

**How the teacher resolves a stale check.** Check again (approve the part as it is now),
delete the part (refuse), or uncheck it (defer: it stays on the sheet, not touchable, and
Explore names it in the intro, as for any unchecked part).

**Option A: a parent waits for its children.** Explore speaks the smallest region under the
finger (`apps/web/src/explore/regionIndex.ts`, lines 109 and 151) and drops untouchable regions
when it loads a sheet (`apps/web/src/explore/loader.ts`, line 94). So a checked parent with an
unchecked child inside it would speak the parent's name over the child's area: a label the
teacher never approved for that spot. Under option A the parent is not touchable until every
drawn child is touchable. The rule is `with_children_checked` in
[`services/api/app/pipeline/approvals.py`](../services/api/app/pipeline/approvals.py), applied
in S5 after the fingerprint rule.

- **Cost.** Deferring a child defers its parent. A teacher who leaves one small part unchecked
  also loses touch on the part around it. Publish still goes ahead with the parts that are
  touchable; the Author page says on the parent's row which parts inside it wait for a check.
- **Exempt.** Spill suggestions (`s1`, ...) are drawn for the teacher and never touchable;
  S5 gives them no parent, `part_views` leaves them out, and `with_children_checked` ignores
  any id passed as a suggestion. The subject silhouette is a top-level field, not a region,
  and lines are not regions; neither is a child in this rule.
- **Which paths the tests exercise.** The synthetic figure has one nested pair, `r2` (inner
  core) inside `r1` (outer chamber), and no spill suggestion. The API test
  `test_a_checked_parent_waits_for_its_unchecked_child` exercises the parent waiting for an
  unchecked child, both becoming touchable once the child is checked, and the parent waiting
  again after the child is unchecked; `test_a_delete_never_moves_a_check_to_other_content`
  exercises deleting a checked child. Grandchildren, a parent cycle, a part added by the
  teacher as a parent, and the suggestion exemption are covered only by the unit tests in
  [`services/api/tests/test_approvals.py`](../services/api/tests/test_approvals.py), on plain
  records. No published demo sheet has nested regions, so no demo sheet shows option A.
- **Option B, the better future design, not built.** Explore would keep unchecked drawn
  regions in its index as silent holes: inside one it says nothing, or plays a short "not
  checked" tone, and the parent stays touchable outside the child. It is more exact, but it
  changes `loader.ts`, `regionIndex.ts` and the touch state machine, and needs its own
  vitest, keyboard and accessibility checks.

**Tests (15), as first written in `88b7173` (amended below for option A).** In [`services/api/tests/test_gate_binding.py`](../services/api/tests/test_gate_binding.py),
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

**Contract amendment for option A.** Written after commit `88b7173`, following Deepak's
option A decision (`TRACKER.html` rev 510, Dec 17, 2026, "INFO 7375: nested parts (option
A)"), and committed before the implementation, with the same xfail(strict=True) marks.

- Under option A, `r1` alone is never touchable on the synthetic figure, because its child
  `r2` is unchecked. So five tests that checked `r1` alone now use `r3` and `r5`, which have no
  children: the normal path, the edit after a check, the re-run, uncheck, and the edit to
  another part. The delete test now also checks `r2`, so that `r1` is touchable before `r2` is
  deleted, and its clearing shows the fingerprint rule.
- Added to `test_gate_binding.py`: `test_a_checked_parent_waits_for_its_unchecked_child`
  (option A) and `test_a_version_published_before_approval_records_answers_404_for_them` (a
  version published before Dec 17, 2026 has no `approvals.json`; asking for it must be a 404,
  not a server error).
- New file [`services/api/tests/test_approvals.py`](../services/api/tests/test_approvals.py):
  five unit tests of the option A rule on plain records. Each imports the module inside the
  test, so the file collects before the module exists.

**Honest limit of the amendment, run on the code at `88b7173` on Dec 17, 2026** (the amended
tests copied into an export of that commit, run with no xfail mark):

- The 6 amended tests and the 2 added API tests fail only at their first check, with 422
  `check.seen: Extra inputs are not permitted`. That shows the interface is missing, not the
  behavior.
- The 5 unit tests fail only at `ModuleNotFoundError: No module named
  'app.pipeline.approvals'`.
- One more test was written with the amendment and **passes** on the code at `88b7173`:
  `test_a_check_may_not_carry_its_own_fingerprints`. A check that sends its own `fingerprints`
  already gets 422 `invalid_request`, because the old check edit forbids any field it does not
  know. So it is not in this commit: it comes with the implementation, unmarked. It guards the
  rule after the change, when the check edit gains a `fingerprints` field that only the server
  may set.
- After the implementation: 13 API tests, 5 fingerprint tests, 5 option A tests.

**Added parts and a neighbor's outline.** An added part takes only pixels no other part
holds, or nests inside one part (`edits.py` docstring, lines 13 to 15), so an add does not move
a neighbor's pixels as the code stands; when it nests, the parent gains a child, which the
unit test `test_adding_a_child_changes_the_parent_and_not_a_bystander` covers. An accepted
Fix outline runs S3 again, and S3 gives contested pixels to the smaller mask, which can change
a neighbor's polygon; `test_each_reviewed_field_changes_the_fingerprint` shows a change of
pieces changes the fingerprint. No API test builds either case end to end with the mock: it
has no recorded SAM answer for an added part or a new outline on this figure.

**Consequences, to change in the implementation commit.** The Author page sends `seen` with
each check (the ETags of the `regions.json` and `report.json` responses it rendered), and
"Mark X checked" sends a check where it sent a rename to the same label. A publish refused
with `checks_stale` lists the parts, each with "Mark X checked" and "Leave X unchecked" (the
uncheck op). `app/demo_sheets.py` replays its edits with the checks last and checks the merged
aortic arch (`r10`) by name, where version 4 counted its rename as a check, so the published
sheets keep the same touchable parts and the recorded question answers still match.
`ask_e2e.py` describes the two parts before Mark all parts checked. `explore_e2e.py` expects
one part fewer to be checked after its rename and its check, because the rename approves
nothing. `fix_e2e.py` and `plan_e2e.py` already press Mark all parts checked after the Fix
outline and the merge, so they do not change. Existing tests that check parts send `seen`;
tests that expected a rename, description, merge or accepted outline to make a part touchable
check it; the test that lists a published version's files gains `approvals.json`.

**Not covered.** The check binds a part to its fingerprint, not to the teacher's identity:
there are no accounts (`PLAN.md` section 10). Nothing proves a person looked at the screen;
the record proves which draft the page had loaded when the check was sent.
