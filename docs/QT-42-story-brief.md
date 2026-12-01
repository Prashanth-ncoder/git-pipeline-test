# QT-42: story brief

## Goal
A developer gets one shared helper, `formatNames(names: string[]): string` in `src/format-names.ts`, that trims, drops empty values, removes case-sensitive duplicates and sorts a name list, so every screen formats names the same way.

## Found in Jira
- **QT-42** (this story, Subtask, To Do): helper behaviour and 8 acceptance criteria.
- **QT-41** (parent, Task, To Do): "Add a tested helper that formats a list of names". Its criteria say trim, drop empties, remove duplicates, sort case-insensitively, return "" for empty. QT-41 does not say whether duplicate removal is case-sensitive; QT-42 does ("Ann, ann"). QT-42 is treated as the authority for this story.
- **QT-43** (QT-41-2, Subtask, To Do): unit tests for the same helper. Out of scope here.
- QT-41 and QT-42 both point to "nCoder scratchpad brief.md" as the parent brief. That file is not in the repository, so it could not be read.
- Comments, issue links and the parent field of QT-42 were not returned by the Jira tools (field-selection calls failed). Any comment or link that adds rules is to be confirmed.

## Found in Confluence
None found. Searches for "formatNames", "QT-41", "QT-42" and "format names" returned 0 results.

## Found in code
Checked `/workspace/stories/QT-42/git-pipeline-test`. The repository holds only `README.md` ("# git-pipeline-test"). `src/format-names.ts` does not exist and there are no callers or test command to read. The helper is new work.

## Acceptance criteria
- **AC1 (export shape):** Given `src/format-names.ts` exists, When a developer imports `formatNames`, Then it is a named export taking `string[]` and returning `string`.
- **AC2 (trim, drop empties, sort):** Given `["bob", " Ann ", "", "Carl"]`, When `formatNames` runs, Then the result is `Ann, bob, Carl`.
- **AC3 (duplicates after trim, case-sensitive):** Given `["Ann", "ann ", "Ann"]`, When `formatNames` runs, Then the result is `Ann, ann`.
- **AC4 (empty list):** Given `[]`, When `formatNames` runs, Then it returns `""`.
- **AC5 (negative, only blank values):** Given `["  ", ""]`, When `formatNames` runs, Then it returns `""`.
- **AC6 (single name, trimmed):** Given one name `" Zoe "`, When `formatNames` runs, Then it returns `Zoe`.
- **AC7 (volume):** Given 1,000 names, When `formatNames` runs, Then it returns sorted, de-duplicated output without error.
- **AC8 (no mutation):** Given an input array, When `formatNames` runs, Then the input array is unchanged.

## Assumptions
- Names are joined with ", " (comma and one space); no "and" wording (out of scope).
- Sorting is case-insensitive, as QT-41 says. Ties (`Ann` and `ann`) keep both, with `Ann` before `ann`, which matches AC3's expected output.
- Trimming uses standard whitespace trimming; a value empty after trimming is dropped.
- Duplicate check is exact string equality after trimming, so `Ann` and `ann` are not duplicates.
- Input is `string[]` as typed; no runtime check for non-string values (out of scope).
- The helper does not mutate its input (AC8).
- No new dependencies.
- The repository's test command is not known; QT-43 owns test execution, so this story adds no tests.

## Open questions
- Does QT-41 intend case-insensitive duplicate removal? Suggested answer: no, follow QT-42 (case-sensitive).
- Is the parent brief "nCoder scratchpad brief.md" available to the team? Suggested answer: treat QT-41 and QT-42 as the full requirement set until it is found.

## Out of scope
- Any UI or API that shows the names (QT-41 and QT-42 both exclude it).
- Localisation and "and" wording.
- Non-string input.
- Unit tests and the test command (QT-43 / QT-41-2).

## nCoder links
- Jira story: https://ncoder.atlassian.net/browse/QT-42
- Parent: https://ncoder.atlassian.net/browse/QT-41
- Story branch: story/QT-42-qt-41-1-formatnames-trims-drops-empties (pull request base: main)
- Confluence page: none (no space chosen)
