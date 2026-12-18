DRAFT, not final

# Action surface map

INFO 7375 final project packet, document 3 of 10. Draft started Dec 17, 2026 on branch
`final/info7375`. Every action the system takes that reaches outside its own process, and the
list of what it must never do. Line numbers are those of the commit that adds this draft. The
permission table is enforced since code change 3 (step 6); the full map comes later.

## Actions

| Action | Model and endpoint | Caller | Gate |
|---|---|---|---|
| Read the figure and plan its parts (S1) | `muse-spark-1.3`, `POST /v1/chat/completions` | `s1` | allowlist, `LIVE=1`, run cap |
| Segment each planned part (S2) | `sam-3.1`, `POST /v1/responses` | `s2` | allowlist, `LIVE=1`, per job cap |
| Fix outline preview | `sam-3.1`, `POST /v1/responses` | `fix` | allowlist, `LIVE=1`, fix cap |
| Transcribe a spoken question | `muse-voice-transcribe-1.0`, `POST /v1/asr/transcribe` | `ask` | allowlist, `LIVE=1`, question cap |
| Answer a question from the figure | `muse-spark-1.3`, `POST /v1/chat/completions` | `ask` | allowlist, `LIVE=1`, question cap |
| Append one line per live call to `eval/live/ledger.jsonl` | none | `LiveCaller` | runs with every live call |
| Publish a version, read-only, never overwritten | none | the teacher, "Publish for students" | the publish gates in [`gates.md`](gates.md) |

Development tools also call the live client, with the callers `smoke`, `latency_spike`,
`s2_bakeoff` and `sam_diagnostic` (Phase 2 mapping, Dec 17, 2026). Since code change 3,
`LiveCaller` refuses any (caller, model id, endpoint) that is not a row of the table in
`services/api/app/meta/permissions.py`: the five product rows above and eight dev rows for
these four tools (`packet/plan.md`, Contract 3).

**Gap: direct calls outside the live client.** Four pre-event spike files, written Oct 24,
2026, call the Meta API with their own `httpx.Client`, not through `LiveCaller`:
`spikes/meta_common.py` (reads the key and the base URL), `spikes/spark_spike.py`,
`spikes/sam_spike.py` and `spikes/voice_spike.py`. A run of one of them, without `--dry-run`,
skips the permission table, the budget stop and the ledger. They need the key in
`services/api/.env` and are kept as a stated gap (Deepak, Dec 17, 2026), with a do-not-run note
in [`spikes/README.md`](../spikes/README.md). Nothing runs them (code inspection, Dec 17, 2026,
at `0cef1f3` plus step 7):

- `Makefile` targets (`:8` install, `:14` dev, `:42` eval, `:46` synthetic-sheet, `:50` check,
  `:55` final-verify, `:60` preflight, `:64` demo-live, `:69` demo-sheets, `:72` demo-mock,
  `:77` results): none names them.
- The pre-commit hook: its only `spikes/` path is `spikes/tracking`
  (`scripts/hooks/pre-commit:72`), the touch test.
- CI: `.github/workflows/tests.yml:51` is `spikes/tracking` too; `.github/workflows/pages.yml`
  runs `scripts/test_site.py` only (`:34`).
- `scripts/demo.sh:26` starts `spikes/tracking/serve.py`; `scripts/preflight.py` names no
  spike.
- `eval/run.py` and `make final-verify` (`scripts/final_verify.py`, `steps()`): no spike.
- Other mentions are comments or docs, not runs: `services/api/app/meta/latency_spike.py:14`,
  `s2_bakeoff.py:48`, `types.py:2` and `:93`, `spikes/tracking/lib/touchtest.js:58`,
  `.env.example:4`. The static test `test_no_module_calls_the_meta_api_directly`
(`services/api/tests/test_allowlist.py`) lists them by name as the only exception, so any other
module that names the Meta API host or its base fails it, and
`test_the_known_direct_callers_still_exist_and_still_name_the_host` fails when one of them is
removed or changed, so the list cannot go stale.

## Must never

| Must never | Enforced in code |
|---|---|
| Make a live Meta call that is not a row of the permission table (any other caller, model id or endpoint; the question path calling SAM) | yes, since code change 3: `services/api/app/meta/permissions.py`, checked first in `LiveCaller._admit` (`services/api/app/meta/live.py:242`), in mock replay too |
| Make a live Meta call without `LIVE=1` | yes: `services/api/app/meta/live.py:248` |
| Go past a run's live call cap | yes: `services/api/app/meta/live.py:249-252` |
| Spend past the $150 budget | yes, since code change 2: `services/api/app/meta/live.py:253`, `LiveCaller._admit`; `services/api/app/meta/cost.py:74-93`; the meter starts from the ledger total, `services/api/app/meta/client.py:131`. Stated limits in `packet/plan.md`, Contract 2 |
| Speak a part's label to a student before the teacher checked that part as it is now | yes, since code change 1: `services/api/app/pipeline/approvals.py`, applied in `services/api/app/render/regions_json.py` |
| Speak the subject label without approval. Stated limit: "The subject label (for example "Heart") is model-generated, is never shown to the teacher on the review screen, and is spoken without approval." (`services/api/app/render/svg.py:295`; `apps/web/src/author/Review.tsx:253`; [`gates.md`](gates.md)) | not enforced in code |
| Speak a line label without approval. Stated limit: "Line labels (for example "mitral valve") are model-generated and shown read-only under "For your information". The teacher cannot edit or refuse a line individually. The only refusal is to not publish." (`apps/web/src/author/Review.tsx:398-413` and `:236-248`; [`gates.md`](gates.md)) | not enforced in code |
