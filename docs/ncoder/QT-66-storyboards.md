# QT-66 storyboards

Parent: QT-66 (Replacement for QT-48: record agent, skill and model per stage). Stories are in build order.

## QT-69 (story 1): Record agent, skill and model per run stage

Frames (who, does, sees, next):

1. **QA lead**: calls `record_stage` for stage "Develop" with agent "coder", skill "python-tests", model "haiku". **Sees**: the saved record returned, with the four fields. **Next**: the record is appended to the run file. (Criterion 1)
2. **QA lead**: calls `record_stage` for stage "Test" on the same file. **Sees**: two records in call order; the first is unchanged. **Next**: none. (Criterion 2)
3. **QA lead**: calls `record_stage` with stage "  Develop  ". **Sees**: the stored stage is "Develop". **Next**: none. (Criterion 3)
4. **QA lead**: calls `record_stage` with a `path` whose folder does not exist. **Sees**: an error; no file is created. **Next**: the caller creates the folder and retries. (Criterion 4, negative; exception type to be confirmed)
5. **QA lead**: calls `record_stage` 1000 times. **Sees**: 1000 records in call order. **Next**: none. (Criterion 5, volume; to be confirmed as required)

Not shown: the empty-stage refusal (QT-68), loading (QT-67).

```mermaid
flowchart LR
  f1["QA lead: record Develop / sees saved record"] --> f2["QA lead: record Test / sees two records in order"]
  f2 --> f3["QA lead: stage with spaces / sees stored stage Develop"]
  f3 --> f4["QA lead: missing folder / sees error, no file"]
  f4 --> f5["QA lead: 1000 calls / sees 1000 records in order"]
```

## QT-68 (story 2): Reject empty or whitespace stage name in record_stage

Frames:

1. **QA lead**: calls `record_stage` with stage "". **Sees**: ValueError; no file written. **Next**: the call is refused. (Criterion 1)
2. **QA lead**: calls `record_stage` with stage "   ". **Sees**: ValueError; no file written. **Next**: none. (Criterion 2)
3. **QA lead**: calls `record_stage` with stage `None`. **Sees**: ValueError; no file written. **Next**: none. (Criterion 3)
4. **QA lead**: calls `record_stage` with stage "" on a file that holds one record. **Sees**: ValueError; the file still holds one record. **Next**: none. (Criterion 4)
5. **QA lead**: calls `record_stage` with stage "A". **Sees**: accepted; stored stage "A". **Next**: none. (Criterion 5, boundary)

Not shown: saving (QT-69), loading (QT-67).

```mermaid
flowchart LR
  g1["QA lead: empty stage / sees ValueError, no file"] --> g2["QA lead: spaces only / sees ValueError, no file"]
  g2 --> g3["QA lead: None / sees ValueError, no file"]
  g3 --> g4["QA lead: empty on file with one record / sees file unchanged"]
  g4 --> g5["QA lead: stage A / sees accepted"]
```

## QT-67 (story 3): Load stage records, empty list when file is missing

Frames:

1. **QA lead**: calls `load_records` on a path with no file. **Sees**: an empty list. **Next**: none. (Criterion 1)
2. **QA lead**: calls `load_records` on a file saved by two `record_stage` calls. **Sees**: both records in call order. **Next**: none. (Criterion 2)
3. **QA lead**: calls `load_records` on a file holding invalid JSON. **Sees**: a JSON decode error. **Next**: none. (Criterion 3, negative)
4. **QA lead**: calls `load_records` on a file holding 1000 records. **Sees**: 1000 records in call order. **Next**: none. (Criterion 4, volume; to be confirmed as required)

```mermaid
flowchart LR
  h1["QA lead: no file / sees empty list"] --> h2["QA lead: two records / sees both in order"]
  h2 --> h3["QA lead: invalid JSON / sees decode error"]
  h3 --> h4["QA lead: 1000 records / sees 1000 in order"]
```
