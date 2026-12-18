DRAFT, not final. Prepared by Claude Code on Dec 17, 2026 from the course prompt and the
repository records, for Deepak's review. The two sentences marked FOR DEEPAK are his to write.

# Brief

INFO 7375 final project packet, document 1 of 10. Describes branch `final/info7375`.

## The need

From `README.md:9-10`: "Talking Tactile turns a printed STEM figure into a raised sheet that
talks. It is for teachers and transcribers who make tactile graphics, and for the blind students
who learn from them."

## Owner

Deepak Kumaran T S.

## Who is affected

FOR DEEPAK: _(one or two sentences, in your words)_

## What success looks like

FOR DEEPAK: _(one or two sentences, in your words)_

## Personas (fictional)

Both people below are fictional. They stand for the two roles in `CLAUDE.md` ("Two users");
no real person was interviewed or tested, and the system has not been tested with blind
students or teachers (`README.md:100-101`).

- **Ms. Ana Torres (fictional), a teacher of students with visual impairments.** She uploads a
  textbook figure, reviews the parts the system found, checks each part, and prints the sheet
  (Author mode).
- **Leo (fictional), a blind student in grade 7.** He explores the printed sheet by touch with a
  phone in a stand above it, hears part names, and asks questions out loud (Explore mode, no
  screen).

## Not for

From the course prompt:

- Replacing a certified braille transcriber.
- Unsupervised student use of unchecked sheets.
- Medical or exam-critical use without teacher review.

## What would make it inappropriate

Drafted from the records, for Deepak to keep, change or remove:

- A sheet whose parts no teacher has checked as they are now. Unchecked parts are not touchable
  (`packet/gates.md`), but the subject label and line labels are spoken without approval
  (`packet/action-surface-map.md`, "Must never").
- A task where a few millimeters of touch error matter: on the demo iPhone the mean fingertip
  error was 7.93 mm, p95 25.77 mm, against a 4 mm goal (`eval/gate-b/RESULTS.md`).
- A setting where the phone or the sheet moves after the corners are set: nothing detects it
  (`docs/EDGE_CASES.md` X5, X6).
- A question that needs an answer in under 2 seconds: release to first spoken word was 5.0 s at
  p50 on a Mac (`eval/qa/VOICE.md`).
- A language other than English: voice was tested on synthetic English clips only
  (`eval/qa/VOICE.md`).
