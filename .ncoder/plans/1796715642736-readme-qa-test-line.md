# NCA-115: add "qa test" line to README.md

## Task
1. Read `README.md`.
2. Use the edit tool once to insert the line `qa test` at the very top of the file, followed by a newline. Leave the rest unchanged.
3. Show the edit tool's exact return value to the user.

## Validation
- `README.md` line 1 is `qa test`; the remaining content is unchanged (`git diff` shows one added line).

## Out of scope
- Any other file, and cleanup of the README's duplicated test sections.
