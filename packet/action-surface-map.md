DRAFT, not final

# Action surface map

INFO 7375 final project packet, document 3 of 10. Draft started Dec 17, 2026 on branch
`final/info7375`. Every action the system takes that reaches outside its own process, and the
list of what it must never do. Line numbers are those of the commit that adds this draft. The
permission table (code change 3, step 6) and the full map come later.

## Actions

| Action | Model and endpoint | Caller | Gate |
|---|---|---|---|
| Read the figure and plan its parts (S1) | `muse-spark-1.3`, `POST /v1/chat/completions` | `s1` | `LIVE=1`, run cap |
| Segment each planned part (S2) | `sam-3.1`, `POST /v1/responses` | `s2` | `LIVE=1`, per job cap |
| Fix outline preview | `sam-3.1`, `POST /v1/responses` | `fix` | `LIVE=1`, fix cap |
| Transcribe a spoken question | `muse-voice-transcribe-1.0`, `POST /v1/asr/transcribe` | `ask` | `LIVE=1`, question cap |
| Answer a question from the figure | `muse-spark-1.3`, `POST /v1/chat/completions` | `ask` | `LIVE=1`, question cap |
| Append one line per live call to `eval/live/ledger.jsonl` | none | `LiveCaller` | runs with every live call |
| Publish a version, read-only, never overwritten | none | the teacher, "Publish for students" | the publish gates in [`gates.md`](gates.md) |

Development tools also call the live client, with the callers `smoke`, `latency_spike`,
`s2_bakeoff` and `sam_diagnostic` (Phase 2 mapping, Dec 17, 2026). Today `LiveCaller` accepts
any path, model and caller: there is no permission table yet.

## Must never

| Must never | Enforced in code |
|---|---|
| Make a live Meta call without `LIVE=1` | yes: `services/api/app/meta/live.py:235` |
| Go past a run's live call cap | yes: `services/api/app/meta/live.py:237-240` |
| Spend past the $150 budget | yes, since code change 2: `services/api/app/meta/live.py:241`, `LiveCaller._admit`; `services/api/app/meta/cost.py:69-88`; the meter starts from the ledger total, `services/api/app/meta/client.py:131`. Stated limits in `packet/plan.md`, Contract 2 |
| Speak a part's label to a student before the teacher checked that part as it is now | yes, since code change 1: `services/api/app/pipeline/approvals.py`, applied in `services/api/app/render/regions_json.py` |
| Speak the subject label without approval. Stated limit: "The subject label (for example "Heart") is model-generated, is never shown to the teacher on the review screen, and is spoken without approval." (`services/api/app/render/svg.py:295`; `apps/web/src/author/Review.tsx:253`; [`gates.md`](gates.md)) | not enforced in code |
| Speak a line label without approval. Stated limit: "Line labels (for example "mitral valve") are model-generated and shown read-only under "For your information". The teacher cannot edit or refuse a line individually. The only refusal is to not publish." (`apps/web/src/author/Review.tsx:398-413` and `:236-248`; [`gates.md`](gates.md)) | not enforced in code |
