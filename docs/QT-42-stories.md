# QT-42 and QT-43: stories, storyboards and UAT plan

Parent: QT-41 "Add a tested helper that formats a list of names". Source brief: docs/QT-42-story-brief.md.
Build order: QT-42 first (the helper), then QT-43 (tests that call it).

## Story QT-42: formatNames helper

**Story (role: developer on the team):** As a developer on the team, I want one helper `formatNames(names: string[]): string` in `src/format-names.ts`, so that every screen formats a name list the same way.

**Points:** 2. **Parent:** QT-41. **Order:** 1.

**Acceptance criteria**

- **AC1 (export shape).** Given `src/format-names.ts` exists, When a developer imports `formatNames`, Then it is a named export taking `string[]` and returning `string`.
- **AC2 (trim, drop empties, sort).** Given the input `["bob", " Ann ", "", "Carl"]`, When `formatNames` runs, Then the result is `Ann, bob, Carl`.
- **AC3 (duplicates after trim, case-sensitive).** Given the input `["Ann", "ann ", "Ann"]`, When `formatNames` runs, Then the result is `Ann, ann`.
- **AC4 (empty list).** Given the input `[]`, When `formatNames` runs, Then it returns `""`.
- **AC5 (negative: only blank values).** Given the input `["  ", ""]`, When `formatNames` runs, Then it returns `""`.
- **AC6 (single name, trimmed).** Given the input `[" Zoe "]`, When `formatNames` runs, Then it returns `Zoe`.
- **AC7 (volume).** Given 1,000 names with duplicates and blanks, When `formatNames` runs, Then it returns sorted, de-duplicated output without error.
- **AC8 (no mutation).** Given an input array, When `formatNames` runs, Then the input array is unchanged.

**Out of scope**

- Any screen or API that shows the names.
- Localisation and "and" wording.
- Non-string input.
- Unit tests and the test command (QT-43).

## Story QT-43: unit tests for formatNames

**Story (role: developer on the team):** As a developer on the team, I want unit tests for `formatNames`, so that a regression in sorting, duplicates, empty input or spacing is caught by the existing test command.

**Points:** 2. **Parent:** QT-41. **Depends on:** QT-42. **Order:** 2.

**Acceptance criteria**

- **AC1 (coverage of the four cases).** Given the unit tests, When they cover sorting, duplicates, empty input and extra spaces, Then each case has at least one test.
- **AC2 (existing command passes).** Given the existing test command, When it runs, Then the new tests pass and no existing test fails.
- **AC3 (negative: broken sort is caught).** Given a sort that ignores case, When the tests run, Then at least one test fails.
- **AC4 (exit status).** Given the test run, When it finishes, Then the command exits with status 0.

**Out of scope**

- The helper's code (QT-42).
- Changing other tests.
- Coverage thresholds (not in the repository).

**Assumption:** the repository's test command is not yet known (the repository has only a README). The command is to be confirmed by the developer; no command is invented here.

## Storyboard QT-42

```mermaid
flowchart LR
  A["Developer: imports formatNames from src/format-names.ts / sees named export, string[] to string (AC1)"] --> B["Developer: passes bob, Ann, empty, Carl / sees Ann, bob, Carl (AC2)"]
  B --> C["Developer: passes Ann, ann, Ann / sees Ann, ann (AC3)"]
  C --> D["Developer: passes empty list / sees empty string (AC4)"]
  D --> E["Developer: passes only blanks / sees empty string (AC5)"]
  E --> F["Developer: passes one padded name / sees Zoe (AC6)"]
  F --> G["Developer: passes 1,000 names / sees sorted, unique output (AC7)"]
  G --> H["Developer: keeps input array / input unchanged (AC8)"]
```

| Frame | Who | Does | Sees | Criterion |
|---|---|---|---|---|
| 1 | Developer | imports `formatNames` | named export, `string[]` to `string` | AC1 |
| 2 | Developer | passes `["bob", " Ann ", "", "Carl"]` | `Ann, bob, Carl` | AC2 |
| 3 | Developer | passes `["Ann", "ann ", "Ann"]` | `Ann, ann` | AC3 |
| 4 | Developer | passes `[]` | `""` | AC4 |
| 5 | Developer | passes `["  ", ""]` (unhappy path) | `""` | AC5 |
| 6 | Developer | passes `[" Zoe "]` | `Zoe` | AC6 |
| 7 | Developer | passes 1,000 names | sorted, unique list, no error | AC7 |
| 8 | Developer | checks the input array after the call | input unchanged | AC8 |

Not shown: none. All eight criteria have a frame.

## Storyboard QT-43

```mermaid
flowchart LR
  A["Developer: runs the test command / sees the suite run (AC2)"] --> B["Developer: reads test names / sees a test for each of sorting, duplicates, empty input, spacing (AC1)"]
  B --> C["Developer: sees all new tests pass / no existing test fails (AC2)"]
  C --> D["Developer: checks exit status / sees status 0 (AC4)"]
  C --> E["Unhappy path: sort ignores case / a test fails (AC3)"]
```

| Frame | Who | Does | Sees | Criterion |
|---|---|---|---|---|
| 1 | Developer | runs the test command | the suite runs | AC2 |
| 2 | Developer | reads the test names | one test each for sorting, duplicates, empty input, spacing | AC1 |
| 3 | Developer | checks results | new tests pass, no existing test fails | AC2 |
| 4 | Developer | checks exit status | status 0 | AC4 |
| 5 | Developer (unhappy path) | runs the tests against a case-blind sort | at least one test fails | AC3 |

Not shown: none.
