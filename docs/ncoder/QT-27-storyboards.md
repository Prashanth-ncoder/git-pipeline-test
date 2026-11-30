# QT-27 storyboards

Persona for all stories: Maintainer of the calc helpers (the developer who owns the calc helper code and its README).

## QT-30 (QT-27-A): Record valid-input baseline

Frames:
1. Maintainer: runs the baseline test on the current commit. Sees: a recorded result for negative, decimal, Number.MAX_VALUE and Number.MIN_VALUE for each helper. Next: values are stored before any change. (AC 1)
2. Maintainer: runs the baseline with a valid non-zero divisor. Sees: the result equals the recorded value. (AC 2)
3. Maintainer: runs the baseline with a non-finite or non-numeric input. Sees: no value is recorded for it. (AC 3, negative)
4. Maintainer: re-runs the suite after the change. Sees: every valid-input result equals its recorded value. (AC 4)

```mermaid
flowchart LR
  A["Maintainer: runs baseline / sees recorded values for valid inputs"] --> B["Maintainer: runs with valid divisor / sees result equal to baseline"]
  B --> C["Maintainer: runs with non-finite input / sees no baseline recorded"]
  C --> D["Maintainer: re-runs after change / sees every valid result unchanged"]
```

Not shown: none.

## QT-31 (QT-27-B): Division-by-zero tests

Frames:
1. Maintainer: runs the test with divisor 0. Sees: RangeError whose message starts with the operation name. (AC 1)
2. Maintainer: runs with dividend 0 and divisor 0, then divisor -0. Sees: the same RangeError. (AC 2)
3. Maintainer: runs with a non-zero divisor. Sees: no error, result equals baseline. (AC 3, negative)
4. Maintainer: runs with divisor Number.MIN_VALUE. Sees: a result, no error. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: divisor 0 / sees RangeError naming the operation"] --> B["Maintainer: 0/0 and -0 / sees the same RangeError"]
  B --> C["Maintainer: non-zero divisor / sees no error, baseline result"]
  C --> D["Maintainer: divisor Number.MIN_VALUE / sees a result"]
```

Not shown: none.

## QT-28 (QT-27-C): Non-numeric and non-finite input tests

Frames:
1. Maintainer: runs with the string "5". Sees: TypeError naming the operation and the argument; no value returned. (AC 1)
2. Maintainer: runs with NaN, Infinity, -Infinity. Sees: TypeError naming the operation and the argument. (AC 2)
3. Maintainer: runs with null, undefined, a boolean or an object. Sees: TypeError naming the operation and the argument. (AC 3, negative)
4. Maintainer: runs with Number.MAX_VALUE and Number.MIN_VALUE. Sees: accepted, result equals baseline. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: string \"5\" / sees TypeError, no value"] --> B["Maintainer: NaN, Infinity, -Infinity / sees TypeError"]
  B --> C["Maintainer: null, undefined, boolean, object / sees TypeError"]
  C --> D["Maintainer: MAX_VALUE, MIN_VALUE / sees accepted result"]
```

Not shown: none.

## QT-29 (QT-27-D): README error section

Frames:
1. Maintainer: opens the README error section. Sees: each error case from QT-25 and QT-26 listed. (AC 1)
2. Maintainer: reads one case. Sees: its error type, message format and one example. (AC 2)
3. Maintainer: runs the README check with no error section (negative). Sees: the check fails and names the missing section. (AC 3)
4. Maintainer: reads a valid-input example. Sees: a returned value, not an error. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: opens README error section / sees every error case"] --> B["Maintainer: reads a case / sees type, format, example"]
  B --> C["Maintainer: check with section missing / sees check fail, names section"]
  B --> D["Maintainer: reads a valid example / sees a returned value"]
```

Not shown: none.

## Dependencies
QT-30 first (baseline values), then QT-31 and QT-28 (error tests use the baseline), then QT-29 (README documents the tested behaviour).
