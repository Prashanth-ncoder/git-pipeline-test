# QT-55 storyboard

Parent: QT-55 "[NCA-106] Story-run agent cannot ask a structured question; run stops at needs you".
Stories: QT-75 (ask a question), QT-76 (record an answer).

## Storyboard

### QT-75: Save a waiting question with ask_question

```mermaid
flowchart LR
    A["Story-run agent: calls ask_question with stage, text, fields / sees a new waiting entry in the question file"] --> B["Story-run agent: calls ask_question again / sees a third entry after the first two, unchanged"]
    B --> C["Story-run agent: calls ask_question with empty stage / sees ValueError, file unchanged"]
    C --> D["Story-run agent: calls ask_question with fields = {} / sees entry saved with status waiting"]
```

Frames:
1. **Story-run agent** does: calls `ask_question(path, "Develop", text, fields)` with no file present. Sees: the file is created with one entry, `status` = `waiting`. Next: the run waits for an answer. Criterion: QT-75 criterion 1.
2. **Story-run agent** does: calls `ask_question` a second time on a file holding two waiting questions. Sees: a third entry appended, the first two unchanged. Criterion: QT-75 criterion 2.
3. **Story-run agent** does: calls `ask_question` with an empty or whitespace-only stage. Sees: ValueError, file unchanged. Criterion: QT-75 criterion 3 (negative).
4. **Story-run agent** does: calls `ask_question` with `fields` = {}. Sees: entry saved with `fields` = {} and `status` = `waiting`. Criterion: QT-75 criterion 4 (boundary).

Not shown: `pytest tests/test_questions.py` (checked by the test suite, not a frame).

### QT-76: Record an answer with answer_question

```mermaid
flowchart LR
    A["Person who answers: calls answer_question with \"yes\" / sees entry answered with user and time"] --> B["Person who answers: calls answer_question with empty answer / sees ValueError, still waiting"]
    B --> C["Person who answers: calls answer_question with whitespace answer / sees ValueError, unchanged"]
    C --> D["Person who answers: calls answer_question with unknown question_id / sees ValueError"]
    D --> E["Person who answers: answers the middle of three questions / sees the other two unchanged"]
```

Frames:
1. **Person who answers** does: calls `answer_question(path, question_id, "yes")` on a waiting question. Sees: `answer` = "yes", `answered_by`, `answered_at` (UTC), `status` = `answered`. Criterion: QT-76 criterion 1.
2. **Person who answers** does: submits an empty answer. Sees: ValueError, question stays `waiting`. Criterion: QT-76 criterion 2 (negative).
3. **Person who answers** does: submits a whitespace-only answer. Sees: ValueError, entry unchanged. Criterion: QT-76 criterion 3 (negative).
4. **Person who answers** does: submits an unknown `question_id`. Sees: ValueError. Criterion: QT-76 criterion 4 (negative; assumed, see brief open questions).
5. **Person who answers** does: answers the middle of three questions. Sees: the other two keep order, `question_id` and status. Criterion: QT-76 criterion 5 (boundary).

Not shown: re-answering an answered question (assumed refused in the brief; no criterion in QT-76 covers it, so it is listed here as an open question).
