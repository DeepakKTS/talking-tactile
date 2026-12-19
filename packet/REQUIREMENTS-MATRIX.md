# Requirements matrix: Talking Tactile as the INFO 7375 Final Project

Phase 0 draft, Dec 17, 2026. Read-only survey of `~/Downloads/talking-tactile` at `219bf15`
(main, 1 commit after `hackathon-submission` = `6d81bf7`; that commit touches only `TODO.md`
and `TRACKER.html`) and the course repo at `origin/main` `fa20c708`.
Moved into `packet/` after Phase 1 (decision "INFO 7375: packet layout"). Phase 2 mapping in section L.

Evidence classes: **CI** code inspection · **FX** fixture or mock output · **LM** live model
output (recorded, with its date) · **HO** human observation (who, when) · **none**.

Status is strict: **met** only with evidence that a reader can open today; otherwise
**partial** or **missing**.

## A. "What agentic means here" (assignment), mapped to the 40-point criterion

| Requirement | Where it lives today | Class | Status | What is needed |
|---|---|---|---|---|
| Loop: observes, decides, acts, records, stops | Candidate: S2 per-part grounding in `services/api/app/pipeline/s2_points.py` (mask observed, spill check decides, one retry at :227-254, flags recorded). Explore touch loop in `apps/web/src/explore/`. Question path `app/ask.py` | CI | partial | Phase 2: choose one loop, name each of the 5 steps with file:line. Honest framing: the system is mostly a staged pipeline; the S2 loop has a retry cap of 1 |
| Exits the author designed | S2: retry cap, "no retry: the points are next to its own" (:242), call failure (:246). Pipeline errors `app/figures.py:246,313` | CI | partial | List every exit with file:line and a test for each |
| A budget | Before Dec 17, 2026 `CostMeter.check` was never called in `app/` (Phase 2 finding), so nothing refused a call. Since step 5: `LiveCaller._admit` holds each live call's worst case on the meter and refuses it past `budget_usd` (150) before it is sent (`app/meta/live.py:234-255`, `app/meta/cost.py:74-93`); the meter starts from the ledger's total (`app/meta/client.py:131`); tests `tests/test_budget_stop.py`, `tests/test_replay_cap.py`. Per-job call ceiling `job_calls` (spark 2, per_part 2, ceiling 60; yaml:57-60), used in `app/meta/client.py:30`. `live_call_cap` 25 (`app/meta/live.py:43`). `fix_call_cap` 30. Question `SessionCap` `app/ask.py:287` | CI | partial | Budget stop enforced and tested (step 5). Still to cite: tests for each call cap. Stated limits: `packet/plan.md`, Contract 2 |
| Tools with a permission policy enforced in code | Since step 6: one table of allowed (caller, model id, endpoint) in `app/meta/permissions.py`, checked first in `LiveCaller._admit` (`app/meta/live.py:242`) before anything is sent, in mock replay too; ask plus SAM refused; static tests keep every live call in `live_client.py` and the four dev tools, and fail when a module under `app/` reaches the Meta API another way (a network library, an httpx client that is not in-process, the base URL constant, the host) or when any other non-test file names the host, the four pre-event spikes apart; tests `tests/test_allowlist.py`. Contributor model ids refused (`app/config.py:166-175`). Key only on the backend. `MetaClient` protocol (`app/meta/client.py:46`). Live calls need `LIVE=1`. CrossSiteGuard and rate limits (`docs/SECURITY.md`, `tests/test_cross_site.py`, `tests/test_rate_limit.py`). Per-figure answer schema limits cited ids (`app/ask.py`) | CI | met for calls through the live client | Table enforced and tested (step 6). Gap: the four pre-event spike scripts in `spikes/` call the Meta API with their own httpx client, outside the table ([`action-surface-map.md`](action-surface-map.md)). Still to cite: the key, cross-site and answer schema tests |
| Memory or state | SQLite jobs and edits (`app/pipeline/db.py`, `edits.py:298-330`), stage cache (`pipeline/cache.py`), locked published versions, `regions.json`, ledger `eval/live/ledger.jsonl`. Not stored: question audio and text (`tests/test_ask_retention.py`) | CI | met (to cite) | file:line and test names in the packet |
| Stop condition not "the model said done" | Deterministic end at S5; publish refused on rule violations (409) and when no part is checked (EDGE_CASES E6); the budget stop, enforced before each live call since step 5 (`tests/test_budget_stop.py`), and call caps | CI | met (to cite) | Cite tests for each |
| Human gate: approve, refuse, defer | Per-part check, merge proposal, publish (`app/pipeline/edits.py`, `apps/web/src/author/Review.tsx`) | CI | partial | Refuse and defer paths need naming (delete? leave unchecked?) |
| Gate bound to what the approver saw | `annotations()` in `edits.py:162-180` adds a part to `verified` on check, label, describe, merge-into, add. Nothing removes it. A later edit (a merge into it, an add taking its pixels, a neighbor's outline fix), or a pipeline re-run that changes S1/S2 output, keeps the check. Nothing records what the teacher saw (overlay, rules report) with the check. Publish refuses only when *no* part is checked | CI | **missing** | Biggest Control gap (30 pts). Phase 2 probe test, then likely Phase 3: bind each check to a hash of the reviewed geometry, label and description; clear or refuse a stale check |
| Runs from a fresh clone | `make install`, `MOCK_META=1 make dev`; README quickstart. Clean-clone test done by the hackathon owner Nov 4 (tracker d10-1) | HO (Nov 4, by tracker) | partial | Re-run from a fresh clone this week; record it |
| Tests | `make check`: pytest, vitest, ruff, eslint, mypy, tsc; scripts tests; tracking node tests; 4 e2e scripts | FX | met (to re-run) | Re-run on the clone at the final commit and cite observed counts (counts in PROJECT_STATUS.md were run on the zip copy, not the clone) |

## B. Evaluation (30)

| Requirement | Where today | Class | Status | What is needed |
|---|---|---|---|---|
| Held-out cases set aside before tuning | None. `eval/qa/questions.jsonl` first committed Oct 30 15:19 (`6648ec8`); the answer prompts `ask_answer*.v2.json` were created after it, Oct 30 18:03 (`4d32e47`); expectations were widened after live runs on Oct 30 (`eval/qa/README.md`); the d9-6 effort change was chosen on the same questions. S2 thresholds (NEST_INSIDE, EDGE_STEP, FILL_DELTA) were chosen "from the five eval figures" (`PLAN.md` S2). All four public eval figures are development data | CI (git) | **missing** | State it plainly. Freeze a new held-out set now, committed with a SHA-256 manifest before any run. Offline deterministic cases unless a live run is approved |
| At least 5 deliberate failure cases | Exist as tests or eval items, to verify: blank or blurry upload (U4), too-thin image (F12), >50 MP (U2), encrypted PDF (F19), publish with rule violation (409), publish with no part checked (E6), off-figure questions (9 of 9, LM Nov), prompt injections (7 of 7, LM Nov), oversized clip (F17) | CI, LM | partial | Verify each runs; list input, expected, observed, command. HEIC refusal: to verify |
| Honest statement of what the sample shows | README Limitations; `eval/gate-b/RESULTS.md` | CI | partial | Sample sizes and what each does not show, in one section |
| Claims no stronger than evidence | README cites files for most numbers | CI | partial | Claims audit in Phase 10 |

## C. Control (30)

| Requirement | Where today | Class | Status | What is needed |
|---|---|---|---|---|
| Gate bound to what the approver saw | see A | CI | **missing** | see A |
| Data boundary | `ATTRIBUTION.md` (licenses per figure, audio, recordings), `docs/PRIVACY.md`, `.gitignore` (`fixtures/private/`, `fixtures/recorded/private_*`) | CI | partial | `data-boundary.md` with every source labeled public / synthetic / internal / personal / unknown, retention and deletion, contest path |
| Action-surface map | Scattered: `docs/SECURITY.md`, `RULES.md` | CI | missing | `action-surface-map.md` |
| Ownership and things it must never do | `CLAUDE.md` "Never", `RULES.md` | CI | partial | Each "never" tied to an enforcing test, or marked policy only |

## D. Controlled failure and audit (20)

| Requirement | Where today | Class | Status | What is needed |
|---|---|---|---|---|
| Failure predicted first (premortem commit) | none | none | missing | Phase 5, Deepak's words, committed alone |
| Triggered on purpose | none | none | missing | Offline script, raw output saved |
| Caught by an independent check | Candidates: answer schema and citation validator (`app/ask.py`); publish refusal | CI | missing as a run | Phase 5 |
| Recovered with review | none | none | missing | Deepak reviews diff and output |
| Audit note with predictions before critique | `docs/review/` holds two fresh-context AI reviews (Nov 3) and `TRIAGE.md`; no predictions recorded before them | CI | partial | New audit per Phase 7, predictions committed first |
| Gap Account | none | none | missing | Phase 7, with Deepak |

## E. Packet integrity and the decision (15)

| Requirement | Where today | Status | What is needed |
|---|---|---|---|
| Ten linked documents, links hold | none | missing | Phase 6; validator names below; link checker |
| Sign-off with real "Not checked" | none | missing | Phase 7, Deepak |
| Driver's seat | none | missing | Phase 9, Deepak |
| Ship / narrow / defer / stop with reasons | none | missing | Phase 9, Deepak |
| Gate device: contract and tests before implementation | `PLAN.md`, `RULES.md`, `docs/regions.schema.json`, `config/tactile_rules.yaml` all first committed Oct 24 in `8cf10c9` ("Add the planning kit as it arrived"), before the backend code | CI (git) | partial | Per-contract git evidence; plus Phase 3 contract-and-tests-first commits |

## F. Demo and stranger run (15)

| Requirement | Where today | Status | What is needed |
|---|---|---|---|
| Recording, 5:00 or less, shows loop, tools, gate | Hackathon video https://www.youtube.com/watch?v=t0WsLi3jYXY (README says 3 minutes). Unknown whether it shows the loop, tools and gate or is narrated in Deepak's own voice | partial | Deepak: new recording or confirm; ffprobe duration; SHA-256 |
| README that survives a stranger | README quickstart exists | partial | Stranger run, or an honest self clean-clone test |
| STRANGER-RUN.md | none | missing | Phase 8 |

## G. Frictional (25)

| Line | Where today | Status | What is needed |
|---|---|---|---|
| Attempts and what happened (8) | Tracker decisions, issues and the log hold dated raw material (Oct 24 to Nov 5) | missing | Interview Deepak; his words only |
| Checked, changed, learned, unresolved (8) | same | missing | same |
| Accepted, modified, rejected from Claude (5) | Tracker notes sometimes say "approved by Deepak" (e.g. `557accb` merge of PR #2) | missing | His account |
| Traceability (4) | commits, tracker | missing | Links per entry |

## H. GitHub posting (25)

| Line | Status | What is needed |
|---|---|---|
| Source and docs posted in the folder (10) | missing | `fall-2026/deepak-s/final-project/` on a new branch and PR, matching the earlier pattern (all five earlier PRs, #35 #45 #60 #72 #79, are open, not merged) |
| Canvas names exact commit and run instructions (8) | missing | Phase 11 |
| Recording link, filename, checksum; submission matches posting (7) | missing | Phase 8 and 11 |

## I. Relative Quartile (50)

Not a checklist. Evidence that would help: the hackathon-to-final diff (`git diff hackathon-submission..HEAD`, today 2 tracker files only), the gate-binding fix, a real held-out set, a real controlled failure, a stranger run.

## J. Other requirements in the assignment text

| Requirement | Status | Note |
|---|---|---|
| README: what it is, language, toolchain, exact commands, what ran, what did not | partial | Existing README lacks assignment header, toolchain versions, "what ran / did not" for this session |
| README says the project changed since the October pitch | missing | Pitch was CueGate (`fall-2026/deepak-s/final-project-film/PROJECT-BRIEF.md`, Oct 14). Deepak's reason, his words |
| SOURCES.md | missing | |
| Privacy: synthetic or public data, fictional personas | partial | Figures are public; voice clips synthetic; Gate B is Deepak's own hand. Personas to add in brief |
| No messages or irreversible actions without a gate | met (to cite) | The system sends no messages. Publishing writes a locked version (reversible by publishing again?) |
| Canvas zip name | missing | Earlier zips: `Sudharsanan_Deepak_INFO7375_JS1.zip`, `..._JS2.zip` (personal repo) |
| MP4 out of GitHub | to check | `.gitignore` covers `eval/**/*.mp4` only, not repo-wide |

Note added Dec 18, 2026 (tracker rev 587): the "Privacy" row above (line 104) says "Gate B is
Deepak's own hand". The Gate B files (`eval/gate-b/`) do not record who made the touches. Deepak
will confirm it.

## K. Course packet validator naming

`lessons/15-supervised-capstone/code/main.py` `ARTIFACTS` expects these files **at the root of
the packet folder**, no prefixes, each with at least 40 non-blank characters:

`brief.md`, `data-boundary.md`, `action-surface-map.md`, `plan.md`, `gates.md`,
**`pre-mortem.md`** (hyphen), `evidence.md`, `artifact.md`, `audit-note.md`,
`transfer-reflection.md`.

The assignment text writes "premortem" and "action-surface map". The working prompt's
fallback names (`01-brief.md` ... `10-transfer-reflection.md`) would fail the validator on all
ten. Recommendation: use the validator's names exactly.

## L. Phase 2: the five elements mapped to code (Dec 17, 2026, clone at 219bf15 + tracker edits)

All paths under `services/api/` unless they say otherwise. Class: code inspection, plus the
probe run (fixture output) where stated.

### 1. Loop (bounded agentic workflow, not an autonomous agent)

Outer loop, the author job, `app/pipeline/runner.py` `run()` :283-313:

| Step | Where |
|---|---|
| Observe | each stage reads the previous stage's cached output (`_Walk.value` :144; S1's `Understanding` read at :296) |
| Decide | S1 verdict `describe_only` ends the job (:297-299). S1's plan decides which parts get a SAM call and how many (`app/pipeline/s2_points.py`; per-job cap from the part count, :414). S2 spill check decides a retry (`s2_points.py` :227-254). Code checks in S3 to S5 |
| Act | Meta calls through `MetaClient` (`app/meta/client.py` :46), live via `LiveCaller.post_*` (`app/meta/live.py`) |
| Record | stage runs to SQLite (`_record` :563-567, `jobs.record_stage`), stage output to the content cache (`_step` :349), one ledger line per live call (`app/meta/live.py` `Ledger.append` :125, written in `_done` before the result is used), cache hits logged (`_hit` :327-331) |
| Stop | S5 done (:300); describe-only (:297-299); any failure recorded with a code (:301-312, codes :104-105); live call cap per job `min(60, 2 + 2 x parts)` (`app/meta/client.py` :28-31, applied `live_client.py` :253 and `s2_points.py` :414, refused in `live.py` `_admit` :213-216); `LIVE=1` required (`live.py` :212) |

Honest limit: the outer loop walks a fixed stage list (`for stage in STAGES[1:]`, :293). The
model changes its course at three points only: the describe-only verdict, the plan's part list
(how many SAM calls), and the S2 spill retry (inner loop, cap 1, not raised).

Explore (`apps/web/src/explore/`) is a perception-action loop with no model in it.

Tests: `tests/test_runner.py::test_describe_only_stops_before_segmenting` (:314),
`tests/test_runner_points.py::test_the_job_finishes_and_calls_sam_once_per_located_part_plus_the_retry` (:154),
`tests/test_live_ledger.py::test_the_run_stops_at_the_cap_before_sending` (:141),
`tests/test_live_client.py::test_each_job_counts_its_own_calls_and_shares_the_meter_and_ledger` (:162).

**Finding: the dollar budget is not enforced on live calls.** `CostMeter.check()`
(`app/meta/cost.py` :61-67) refuses a call past `budget_usd`, but nothing in `app/` calls it;
only `tests/test_meta.py::test_cost_meter_refuses_a_call_that_would_pass_the_budget` (:116)
does. The live path calls `meter.record()` after the response (`live.py` :249), which adds
the cost and logs a warning at 70 and 90 percent (`cost.py` :69-78). `runner.py` :105 maps
`BudgetExceededError` to "budget", but no live call raises it. The cost module's docstring
(`cost.py` :1-3) and `docs/SECURITY.md` :38 ("The budget stop counts per process") describe
a stop that does not run. What is enforced: call counts (per job, per run, fix cap 30 at
`app/figures.py` :302, questions per session `app/ask.py` `SessionCap` :287-299, rate limits).

Note, Dec 17, 2026 (INFO 7375 step 5): fixed in code. Each live call's worst case is held and checked before it is sent (`app/meta/live.py:227-243`, `app/meta/cost.py:69-88`), and the meter starts from the ledger's total (`app/meta/client.py:131`); tests in `tests/test_budget_stop.py`. The finding above is kept as written.

### 2. Tools and the permission policy

| Policy | Enforced where | Test |
|---|---|---|
| Standard models only, Contributor ids refused | `app/config.py` :166-175 (config load) | `tests/test_config.py::test_a_contributor_model_is_refused` (:219) |
| No live call without `LIVE=1`; LIVE never read from `.env` | `app/meta/live.py` :1-10, :64, :212 | `tests/test_live_gate.py` (:38, :44), network guard in `tests/conftest.py` |
| Per-job, per-run, fix and question caps | see above | see above |
| Key stays on the backend | `app/meta/live.py` `load_key`, `redact` :203 | (to cite) |
| Cross-site requests refused, rate limits | `docs/SECURITY.md`; middleware | `tests/test_cross_site.py`, `tests/test_rate_limit.py` |
| Answer may cite only this figure's part ids | per-figure JSON schema in `app/ask.py` | `tests/test_ask.py` (to cite) |

**Gap:** no table of allowed (caller, model, endpoint). `LiveCaller.post_json`, `post_sse`
and `post_multipart` accept any `path`, `model` and `caller` string; `_admit` (:206-217)
checks only LIVE and the cap. The product calls are fixed by construction in
`app/meta/live_client.py` (s1 `/chat/completions` :224-227; s2 and fix `/responses`
:269-272, :300-303; ask `/asr/transcribe` :331-334 and `/chat/completions` :360-363). Four
dev tools call `LiveCaller` directly with their own caller names: `app/meta/smoke.py`
(`smoke`), `latency_spike.py`, `s2_bakeoff.py`, `sam_diagnostic.py`. `app/ask.py` receives a
full `MetaClient`, so nothing in code stops the question path from calling `segment`.

Note, Dec 17, 2026 (INFO 7375 step 6): fixed in code. One table of allowed (caller, model id, endpoint), `app/meta/permissions.py`, is checked first in `LiveCaller._admit` (`app/meta/live.py:242`); an unlisted call raises `PermissionRefusedError` before anything is sent. `app/ask.py` still receives a full `MetaClient`, but a `segment` call from the question path would be refused, since the table has no `ask` row for SAM. Tests in `tests/test_allowlist.py`. The gap above is kept as written.

### 3. Memory and state

SQLite jobs (`app/pipeline/jobs.py`, `db.py`); teacher edits as an append-only versioned log
(`app/pipeline/edits.py` :298-330); the stage cache keyed by content and pipeline version
(`app/pipeline/cache.py`, `runner.py` :226-240); published versions locked
(`app/figures.py` :115 refuses overwriting a version); `eval/live/ledger.jsonl`. Not kept:
question audio, transcript and text (`tests/test_ask_retention.py::test_a_question_leaves_no_audio_transcript_or_question_text_behind` :66);
camera frames stay in the browser.

### 4. Stop conditions not decided by the model saying it is done

S5 completes the job; describe-only is a verdict field the code acts on, not "done";
publish is refused on rule violations (409 `rules_violated`, `tests/test_api_figures.py` :674,
:712), on an unchecked rules report (409 `rules_unchecked` :730), and when nothing is
touchable (409 `nothing_touchable`, `app/figures.py` :170-181, test :988); call caps; S2 retry
cap 1. The dollar budget is not one of them today (see 1).

Note, Dec 17, 2026 (INFO 7375 step 5): the dollar budget is now one of them; see the note under 1.

### 5. Human gate

Approve: `check` edit (one or many parts), label, describe, accept a Fix outline, merge into,
add (`app/pipeline/edits.py` :1-23). Refuse: `delete`. Defer: leave a part unchecked; it is
raised on the sheet but not touchable, and Explore names it in the intro. Publish is the
sheet-level gate.

**Gap: the check is not bound to what the teacher saw.**
- `annotations()` (`edits.py` :162-180) builds `verified` by adding part ids from the edit
  log. Nothing removes an id, and nothing compares geometry.
- Part ids are positions in S2's list (`app/geometry/reconcile.py` :102, `r{i+1}`). A re-run
  that lists parts in another order would attach an old check to a different part (code
  inspection; not demonstrated).
- Probe B (fixture output, `packet/evidence/raw/2026-12-17-phase2-gate-probe.py` and `.txt`, run Dec 17): check r1 on a letter job,
  then a new job for the same figure on A4. r1's polygon changed (first point
  [73.99, 45.38] to [72.26, 57.54]) and r1 stayed touchable.
- Probe C (same run): the published `regions.json` carries `touchable` and
  `verified_by_teacher` per region and nothing about what was reviewed: no hash, no version
  shown, no time.
- Probe A (same run) did not show a gap: deleting r2 (r1's child) left r1's polygon the same
  (4402.5 mm2, 65 points). Recorded as inconclusive, not as a gap.
- Publish refuses only when no part is touchable; unchecked parts publish as untouchable.
