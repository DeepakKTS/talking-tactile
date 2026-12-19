# STRANGER-RUN

No stranger run happened. In Deepak's words (tracker rev 540): "self-test, not a stranger run;
I built the project". No one else was available (rev 538: "No one available.
No participant has been identified, and no consent to be named has been obtained.").

A self-test by the author can show that the README's commands work on a fresh clone. It cannot
show that a newcomer can follow the README.

## Record 1: Deepak's hand self-test

Structure prepared by Claude Code on Dec 19, 2026. Every "Observation" line is Deepak's to fill
as he runs each step; until then this record is empty.

- Runner: Deepak Kumaran T S
- Date and start time:
- Machine and OS:
- Commit cloned (`git rev-parse --short HEAD` in the clone):
- README followed: the copy in the clone, nothing else open

Note before starting: the README's clone command (step 1) clones the default branch, `main`.
Until main is pushed in Phase 11, main does not hold the final-project work. A run before then
clones the branch instead: `git clone --branch final/info7375 https://github.com/DeepakKTS/talking-tactile.git`.
Record which command was used.

### Steps, as the README gives them

The README line numbers are those of the README at the commit cloned; check them against the
clone before starting.

#### 1. Clone (README, "The one command")

```
git clone https://github.com/DeepakKTS/talking-tactile.git
```

Observation:

#### 2. Enter the folder

```
cd talking-tactile
```

Observation:

#### 3. Install (README, "The one command")

Needs macOS or Linux, uv, Node 24 and liblouis (`brew install liblouis`, or
`apt install liblouis-bin liblouis-data`).

```
make install
```

Observation:

#### 4. The one verification command (README, "The one command")

```
make final-verify
```

Observation:

#### 5. The controlled failure (README, "Every command")

```
make controlled-failure
```

Observation:

#### 6. Start in mock mode (README, "Try it in mock mode")

```
MOCK_META=1 make dev
```

Observation:

#### 7. Upload the heart (README, mock step 1)

Once the API answers (the first start can take 40 s), open http://localhost:5173/author, choose
`fixtures/heart.png`, keep the default options and press "Make a tactile sheet".

Observation:

#### 8. Review (README, mock step 2)

Wait for "Ready for review." (about 25 s). The "Needs you" list shows the septum, and a merge
proposal shows the aortic arch.

Observation:

#### 9. Check and publish (README, mock step 3)

Press "Mark all parts checked", confirm, then "Publish for students".

Observation:

#### 10. Explore (README, mock step 4)

Press "Open version 1 in Explore", then Enter or "Start exploring": Explore says the sheet's
title and summary.

Observation:

#### 11. Questions in mock mode (README, after the mock steps)

The README's words: "To try questions, on a fresh clone run `make demo-sheets` before
`MOCK_META=1 make dev` (about a minute, no network). It publishes both sheets that way and
prints their Explore links; a question from `eval/qa/questions.jsonl`, typed with no finger on
the sheet, then gets its recorded answer."

```
make demo-sheets
MOCK_META=1 make dev
```

(The README does not say what to do with the server started in step 6.)

Observation:

#### 12. All tests, lint and types (README, "Every command")

```
make check
```

Observation:

#### Not in this run

"Run it live with a phone" (README) needs `MODEL_API_KEY` and an iPhone. A live call needs
Deepak's approval for that run, with the cost stated first. If he runs it, add it here as a
separate step.

### Where I got stuck

(empty)

### What changed because of this run

Each README or code change made after the run, with its commit. (empty)

## Record 2: shell run by Claude Code from a fresh clone. Not a stranger run, and not by Deepak.

(running on Dec 19, 2026; filled in below when it ends)
