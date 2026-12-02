# QT-66 storyboards

Parent: QT-66 (record agent, skill and model per run stage). Build order: QT-69, then QT-68, then QT-67.
Source of truth for each story: its Jira description (QT-69, QT-68, QT-67).

## QT-69: Record agent, skill and model per run stage

Role: QA lead. Frames show the calls to `record_stage` in `qa_pipeline/record.py` and the file they write.

| # | Who | Does | Sees | Next | Criterion |
|---|-----|------|------|------|-----------|
| 1 | QA lead | calls `record_stage` with stage "Develop", agent "coder", skill "python-tests", model "haiku" on a new path | the file holds a JSON list of one record with keys `stage`, `agent`, `skill`, `model` | ends | QT-69 AC1 |
| 2 | QA lead | calls `record_stage` with stage "Test" on the same file | two records, in call order; the first is unchanged | ends | QT-69 AC2 |
| 3 | QA lead | calls `record_stage` with stage "  Develop  " | the stored `stage` is "Develop" | ends | QT-69 AC3 |
| 4 | QA lead | calls `record_stage` with a `path` whose parent folder does not exist | an error (`FileNotFoundError`); no file is created | ends | QT-69 AC4 (negative) |
| 5 | QA lead | calls `record_stage` 1000 times in sequence | the file holds 1000 records in call order | ends | QT-69 AC5 (volume, to be confirmed as required) |

Flowchart:

```mermaid
flowchart LR
  A["QA lead: record_stage Develop/coder/python-tests/haiku"] --> B["File: 1 record, 4 keys"]
  B --> C["QA lead: record_stage Test"]
  C --> D["File: 2 records, first unchanged"]
  D --> E["QA lead: stage '  Develop  '"]
  E --> F["Stored stage is 'Develop'"]
  F --> G["QA lead: missing parent folder"]
  G --> H["FileNotFoundError, no file created"]
  H --> I["QA lead: 1000 calls"]
  I --> J["File: 1000 records in order"]
```

Not shown: none.

## QT-68: Reject empty or whitespace stage name in record_stage

Role: QA lead. Frames show `record_stage` rejecting bad stage names before any file is touched.

| # | Who | Does | Sees | Next | Criterion |
|---|-----|------|------|------|-----------|
| 1 | QA lead | calls `record_stage` with stage "" on a path with no file | `ValueError`; no file is written | ends | QT-68 AC1 (negative) |
| 2 | QA lead | calls `record_stage` with stage "   " on a path with no file | `ValueError`; no file is written | ends | QT-68 AC2 (negative) |
| 3 | QA lead | calls `record_stage` with stage `None` on a path with no file | `ValueError`; no file is written | ends | QT-68 AC3 (negative) |
| 4 | QA lead | calls `record_stage` with stage "" on a file that holds one record | `ValueError`; the file still holds only that one record | ends | QT-68 AC4 (negative, existing file) |
| 5 | QA lead | calls `record_stage` with stage "A" | accepted; stored `stage` is "A" | ends | QT-68 AC5 (boundary) |

Flowchart:

```mermaid
flowchart LR
  A["QA lead: stage empty"] --> B["ValueError, no file written"]
  C["QA lead: stage whitespace"] --> D["ValueError, no file written"]
  E["QA lead: stage None"] --> F["ValueError, no file written"]
  G["QA lead: stage empty, file has 1 record"] --> H["ValueError, file still 1 record"]
  I["QA lead: stage A"] --> J["Accepted, stored stage A"]
```

Not shown: none. The negative cases are the story; the boundary case is criterion 5.

## QT-67: Load stage records, empty list when file is missing

Role: QA lead. Frames show `load_records` reading the trace back, and the empty and error cases.

| # | Who | Does | Sees | Next | Criterion |
|---|-----|------|------|------|-----------|
| 1 | QA lead | calls `load_records` on a file with two records saved by `record_stage` ("Design", then "Test") | both records, in call order | ends | QT-67 AC1 |
| 2 | QA lead | calls `load_records` on a path with no file | `[]` | ends | QT-67 AC2 |
| 3 | QA lead | calls `load_records` on a file holding invalid JSON | `json.JSONDecodeError` | ends | QT-67 AC3 (negative) |
| 4 | QA lead | calls `load_records` on an empty (zero-byte) file | `json.JSONDecodeError` (current behaviour, assumption A2) | ends | QT-67 AC4 (boundary) |
| 5 | QA lead | calls `load_records` on a file holding 1000 records | 1000 records, in call order (to be confirmed as required, Q1) | ends | QT-67 AC5 (volume) |
| 6 | QA lead | calls `load_records` on any file | the file bytes are unchanged | ends | QT-67 AC6 (read-only) |

Flowchart:

```mermaid
flowchart LR
  A["QA lead: load_records, 2 records"] --> B["Both records, in order"]
  C["QA lead: load_records, no file"] --> D["[]"]
  E["QA lead: load_records, invalid JSON"] --> F["json.JSONDecodeError"]
  G["QA lead: load_records, empty file"] --> H["json.JSONDecodeError"]
  I["QA lead: load_records, 1000 records"] --> J["1000 records, in order"]
  K["QA lead: load_records, any file"] --> L["File bytes unchanged"]
```

Not shown: none.
