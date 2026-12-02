## Goal
A developer gets one tested helper, `formatNames(names: string[]): string`, that turns a list of names into a clean, sorted, de-duplicated display string, so the team stops writing this logic inline.

## Found in Jira
- QT-41 (this story, Task, To Do, unassigned, no components, no labels). Reporter: PrashanthBakarapu.
- No parent epic, sub-tasks, issue links or remote links were returned by the read. Parent and sub-task fields could not be read through this connector (field-list error), so the links are to be confirmed.
- Comments: not returned by the read. To be confirmed.
- Related tickets by JQL in project QT: none. Text search in other projects (NCA, KAN) shares no key words that link to this story. No conflicts found.

## Found in Confluence
- Searched for QT-41, formatNames and "format names" (CQL, space-wide). One hit: Release Notes | devnext-aws | 2026-12-01 (NCA space). It mentions neither QT-41 nor formatNames, so it settles nothing here.
- No page defines this helper, its output format or its test command. None found.

## Found in code
- Code checked, partially: the local workspace holds only `README.md` (one line: `# git-pipeline-test`). There is no `src/` folder and no `src/format-names.ts`.
- `formatNames` does not exist in the code graph (nothing for this repo yet).
- GitHub repository `ncoder/git-pipeline-test` returns 404 for branches, commits and file reads. The branch `story/QT-41-add-a-tested-helper-that-formats-a-list` could not be read. Code state on that branch: to be confirmed.
- Package or test tooling: no `package.json` seen locally. The existing test command is to be confirmed.

## Acceptance criteria
1. Given `src/format-names.ts` exists, When a developer imports `formatNames`, Then it is a function taking `string[]` and returning `string`.
2. Given `["bob", " Ann ", "", "Carl"]`, When `formatNames` runs, Then empty values are dropped, spaces trimmed, and names sorted case-insensitively: `Ann, bob, Carl` (separator per A2).
3. Given `["Ann", "ann ", "Ann"]`, When `formatNames` runs, Then exact duplicates after trimming are removed once (case-sensitive per A3): `Ann, ann`.
4. Given an empty list `[]`, When `formatNames` runs, Then it returns `""`.
5. Given names that are only spaces, such as `["  ", ""]`, When `formatNames` runs, Then it returns `""` (negative case).
6. Given a list of one name, When `formatNames` runs, Then it returns that name trimmed, with no separator.
7. Given a list of 1,000 names, When `formatNames` runs, Then it returns sorted, de-duplicated output without error.
8. Given an input array, When `formatNames` runs, Then the input array is not changed.
9. Given the existing test command, When it runs, Then the new unit tests (sorting, duplicates, empty input, extra spaces) pass and no existing test fails.

## Assumptions
- A1: The helper is a named export `formatNames` in `src/format-names.ts`; the directory is created if missing.
- A2: Names are joined with `, `.
- A3: Duplicate removal is case-sensitive after trimming; `Ann` and `ann` both remain.
- A4: Sorting is case-insensitive via lowercase comparison; ties keep their trimmed order.
- A5: Only leading and trailing spaces are trimmed; inner spaces are kept.
- A6: The repo's own test command and runner are used; the command is to be confirmed.

## Open questions
- Q1: Separator `, `? Suggested: yes (A2).
- Q2: Should `Ann` and `ann` count as duplicates? Suggested: no (A3).
- Q3: What is the exact existing test command? Suggested: read `package.json` on the story branch; if none, the team must confirm it before AC 9 can pass.
- Q4: Accept `null` or `undefined` entries? Suggested: no, the signature is `string[]`.

## Out of scope
- Any UI, page or API that shows the formatted names.
- Localisation, Oxford comma or "and" wording.
- Changing other helpers or existing tests.
- Non-string input handling.

## Original request
**Acceptance criteria**

1. A function `formatNames(names: string[]): string` exists in `src/format-names.ts`.
2. It trims spaces, drops empty values, removes duplicates, and sorts case-insensitively.
3. It returns `""` for an empty list.
4. Unit tests cover: sorting, duplicates, empty input, and extra spaces.
5. The existing test command passes.

## nCoder links
- Story branch: `story/QT-41-add-a-tested-helper-that-formats-a-list` (not readable from GitHub at the time of this brief)
- Pull request base: `main`
- Story org: genisis-technology-solutions
- Confluence page: none (no Confluence space chosen for this run)
