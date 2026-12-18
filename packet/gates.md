DRAFT, not final

# Gates

INFO 7375 final project packet, document 5 of 10. Draft started Dec 17, 2026 on branch
`final/info7375`. A gate here is a point where the system stops until a person or a rule in
code lets it go on. Line numbers are those of the commit that adds this draft. The full gate
list, with who opens each gate and what happens on a refusal, comes in Phase 6.

## Gates in code

| Gate | Where | Enforced in code |
|---|---|---|
| A live Meta call must be a row of the permission table (caller, model id, endpoint) | `services/api/app/meta/permissions.py`, checked first in `LiveCaller._admit` (`services/api/app/meta/live.py:242`) | yes, since code change 3 |
| A live Meta call needs `LIVE=1` in the process environment | `services/api/app/meta/live.py:248` | yes |
| A run stops at its live call cap | `services/api/app/meta/live.py:249-252`; per job `services/api/app/pipeline/s2_points.py:414`; Fix outline `services/api/app/figures.py:375`; questions `services/api/app/ask.py:340` and `:355` | yes |
| The $150 budget stops live calls | Each live call's worst case is held and checked before it is sent (`services/api/app/meta/live.py:253`, `LiveCaller._admit`; `services/api/app/meta/cost.py:74-93`; the meter starts from the ledger total, `services/api/app/meta/client.py:131`) | yes, since code change 2 |
| A teacher's check is bound to the draft the page showed | `_bind_check`, `services/api/app/figures.py:563`; `view_stale` at `:574` and `:584` | yes, since code change 1 |
| Publish refuses a sheet that breaks a tactile rule or has no rules report | `check_report`, `services/api/app/figures.py:218` (`rules_unchecked` `:226`, `rules_violated` `:234`) | yes |
| Publish refuses while any check is stale | `approval_records`, `services/api/app/figures.py:261` (`checks_stale` `:271`) | yes, since code change 1 |
| Publish refuses a sheet with nothing touchable | `check_touchable`, `services/api/app/figures.py:210` (`nothing_touchable` `:215`) | yes |

## Stated limits

- "The subject label (for example "Heart") is model-generated, is never shown to the teacher on the review screen, and is spoken without approval."
  - Not shown: no file in `apps/web/src/author/` refers to the subject. The label exists in
    the draft only as the `data-label` attribute of the silhouette path in `tactile.svg`
    (`services/api/app/render/svg.py:295`), and the review shows that file as an image
    (`apps/web/src/author/Review.tsx:253`), so the attribute is not visible text.
  - Spoken: Explore keeps the subject's silhouette, "where a finger on no part hears the
    subject's name" (`apps/web/src/explore/regionIndex.ts:73`, set at `:113-118`).
- "Line labels (for example "mitral valve") are model-generated and shown read-only under "For your information". The teacher cannot edit or refuse a line individually. The only refusal is to not publish."
  - Shown read-only: `forYourInformation` turns each line into a note
    (`apps/web/src/author/Review.tsx:398-413`), listed under "For your information"
    (`apps/web/src/author/Review.tsx:236-248`) with no button or field.
  - No edit: every edit op in `services/api/app/pipeline/edits.py` names a region; none names
    a line.
  - Spoken: Explore says a line's label when a finger crosses between the two regions it
    separates (`apps/web/src/explore/regionIndex.ts:111`).
