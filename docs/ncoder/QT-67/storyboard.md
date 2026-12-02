# Storyboard: QT-67, Load stage records

## QT-67: Load stage records (QA lead reads a run trace)

Frames:

1. **QA lead**: calls `load_records` on a run file that has two records. **Sees** both records, "Design" then "Test", in the order they were saved. **Next**: the trace is ready to read. Shows: happy path.
2. **QA lead**: calls `load_records` for a run with no recorded file. **Sees** an empty list. **Next**: nothing is shown as failed; the run has no trace yet. Shows: missing file.
3. **QA lead** (unhappy path): calls `load_records` on a damaged file (invalid JSON or zero bytes). **Sees** a JSON decode error, not an empty list. **Next**: the file must be repaired or recorded again. Shows: negative and boundary, invalid JSON and empty file.
4. **QA lead**: calls `load_records` on a run with 1000 records. **Sees** all 1000 records in call order. **Next**: trace is readable. Shows: volume (to be confirmed, Q1).
5. **QA lead**: calls `load_records` on any run file. **Sees** the file unchanged afterwards. **Next**: the trace can be read again. Shows: read-only.

Mermaid:

```mermaid
flowchart LR
  A["QA lead: calls load_records on 2-record file / sees Design then Test"] --> B["QA lead: calls load_records, no file / sees []"]
  B --> C["QA lead: calls load_records, damaged file / sees JSONDecodeError"]
  C --> D["QA lead: calls load_records, 1000 records / sees 1000 in order"]
  D --> E["QA lead: file read again / sees bytes unchanged"]
```

Criteria shown: happy path, missing file, invalid JSON, empty file, volume (1000), read-only. Not shown: none.
