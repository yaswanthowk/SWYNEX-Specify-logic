# Validation plan and evidence

## Plan

| Step | Check | Pass condition |
|---|---|---|
| 1 | Structure of `practice-data.csv` | Six documented fields, 16 records, unique IDs, only 0/1, all 16 combinations present |
| 2 | Normal input | The rules give the supplied `expected_output` on all 16 rows |
| 3 | Missing or empty input | The record is rejected and the empty field is named |
| 4 | Constraint violation | The record is rejected and the invalid field is named |
| 5 | Sensitivity | Ignoring any one signal causes at least one mismatch |

In step 2, **expected** is read from the supplied file and **observed** is calculated by `src/validate_logic.py` from the specified rules.

## Completed validation template

The three test IDs come from the supplied template. They are separate from practice records T01–T03, which happen to use the same labels.

| Test | Case | Expected | Observed | Result | Evidence |
|---|---|---|---|---|---|
| T01 | Normal input | 16 of 16 practice rows match | 16 of 16 match | PASS | `practice-data-results.csv`, log `[PRACTICE]` |
| T02 | Missing or empty input | S01 and S02 rejected, empty field named | S01: `INVALID_MISSING:input_b`; S02: `INVALID_MISSING:reset` | PASS | `synthetic-results.csv`, log `[SYNTHETIC]` |
| T03 | Constraint violation | S03 and S04 rejected, invalid field named | S03: `INVALID_VALUE:enable`; S04: `INVALID_VALUE:input_a` | PASS | `synthetic-results.csv`, log `[SYNTHETIC]` |

Machine-readable version: [`output/validation-results.csv`](../output/validation-results.csv)

## Practice data, row by row

| Case | `reset` | `enable` | `input_a` | `input_b` | Expected | Observed | Result |
|---|---|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| T02 | 0 | 0 | 0 | 1 | 0 | 0 | PASS |
| T03 | 0 | 0 | 1 | 0 | 0 | 0 | PASS |
| T04 | 0 | 0 | 1 | 1 | 0 | 0 | PASS |
| T05 | 0 | 1 | 0 | 0 | 0 | 0 | PASS |
| T06 | 0 | 1 | 0 | 1 | 0 | 0 | PASS |
| T07 | 0 | 1 | 1 | 0 | 0 | 0 | PASS |
| T08 | 0 | 1 | 1 | 1 | 1 | 1 | PASS |
| T09 | 1 | 0 | 0 | 0 | 0 | 0 | PASS |
| T10 | 1 | 0 | 0 | 1 | 0 | 0 | PASS |
| T11 | 1 | 0 | 1 | 0 | 0 | 0 | PASS |
| T12 | 1 | 0 | 1 | 1 | 0 | 0 | PASS |
| T13 | 1 | 1 | 0 | 0 | 0 | 0 | PASS |
| T14 | 1 | 1 | 0 | 1 | 0 | 0 | PASS |
| T15 | 1 | 1 | 1 | 0 | 0 | 0 | PASS |
| T16 | 1 | 1 | 1 | 1 | 0 | 0 | PASS |

**Result: 16 of 16 rows match.**

## Synthetic invalid cases

These four records were created for this task. They are not part of the supplied data.

| Case | `reset` | `enable` | `input_a` | `input_b` | Expected | Observed | Result |
|---|---|---|---|---|---|---|---|
| S01 | 0 | 1 | 1 | *(empty)* | INVALID_MISSING:input_b | INVALID_MISSING:input_b | PASS |
| S02 | *(empty)* | 1 | 1 | 1 | INVALID_MISSING:reset | INVALID_MISSING:reset | PASS |
| S03 | 0 | 2 | 1 | 1 | INVALID_VALUE:enable | INVALID_VALUE:enable | PASS |
| S04 | 0 | 1 | X | 1 | INVALID_VALUE:input_a | INVALID_VALUE:input_a | PASS |

## Sensitivity check

This shows the practice data can catch a wrong rule. Each line removes one signal from the rules.

| Signal ignored | Practice row that mismatches |
|---|---|
| `reset` | T16 |
| `enable` | T04 |
| `input_a` | T06 |
| `input_b` | T07 |

## Full log

The complete output of the run is in [`output/validation-log.txt`](../output/validation-log.txt).

```
SWYNEX Task 1 - Specify logic - validation log
Python 3.13.18
practice-data.csv sha256 2c3cc5626ea8f8bcdc7d1678011dccf015e9f2deb80d73d725d78f33e36e2d64

[STRUCTURE] practice-data.csv
  PASS  field names match the data dictionary
  PASS  16 records
  PASS  case_id present and unique
  PASS  every value is 0 or 1
  PASS  all 16 input combinations covered

[PRACTICE] expected_output from file vs observed from specified rules
  T01  reset=0 enable=0 input_a=0 input_b=0  expected=0 observed=0  PASS
  T02  reset=0 enable=0 input_a=0 input_b=1  expected=0 observed=0  PASS
  T03  reset=0 enable=0 input_a=1 input_b=0  expected=0 observed=0  PASS
  T04  reset=0 enable=0 input_a=1 input_b=1  expected=0 observed=0  PASS
  T05  reset=0 enable=1 input_a=0 input_b=0  expected=0 observed=0  PASS
  T06  reset=0 enable=1 input_a=0 input_b=1  expected=0 observed=0  PASS
  T07  reset=0 enable=1 input_a=1 input_b=0  expected=0 observed=0  PASS
  T08  reset=0 enable=1 input_a=1 input_b=1  expected=1 observed=1  PASS
  T09  reset=1 enable=0 input_a=0 input_b=0  expected=0 observed=0  PASS
  T10  reset=1 enable=0 input_a=0 input_b=1  expected=0 observed=0  PASS
  T11  reset=1 enable=0 input_a=1 input_b=0  expected=0 observed=0  PASS
  T12  reset=1 enable=0 input_a=1 input_b=1  expected=0 observed=0  PASS
  T13  reset=1 enable=1 input_a=0 input_b=0  expected=0 observed=0  PASS
  T14  reset=1 enable=1 input_a=0 input_b=1  expected=0 observed=0  PASS
  T15  reset=1 enable=1 input_a=1 input_b=0  expected=0 observed=0  PASS
  T16  reset=1 enable=1 input_a=1 input_b=1  expected=0 observed=0  PASS
  16 of 16 rows match

[SYNTHETIC] invalid inputs must be rejected, not repaired
  S01  reset=0 enable=1 input_a=1 input_b=<empty>  expected=INVALID_MISSING:input_b observed=INVALID_MISSING:input_b  PASS
  S02  reset=<empty> enable=1 input_a=1 input_b=1  expected=INVALID_MISSING:reset observed=INVALID_MISSING:reset  PASS
  S03  reset=0 enable=2 input_a=1 input_b=1  expected=INVALID_VALUE:enable observed=INVALID_VALUE:enable  PASS
  S04  reset=0 enable=1 input_a=X input_b=1  expected=INVALID_VALUE:input_a observed=INVALID_VALUE:input_a  PASS

[SENSITIVITY] a rule with one signal ignored must mismatch the data
  ignore reset    mismatches at T16  CAUGHT
  ignore enable   mismatches at T04  CAUGHT
  ignore input_a  mismatches at T06  CAUGHT
  ignore input_b  mismatches at T07  CAUGHT

[TEMPLATE] validation-template.csv, completed
  T01  Normal input  PASS
  T02  Missing or empty input  PASS
  T03  Constraint violation  PASS

OVERALL PASS
```
