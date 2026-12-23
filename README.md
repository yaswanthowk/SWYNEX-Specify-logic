# SWYNEX-Specify-logic

Task 1 of the SWYNEX Technologies VLSI Design Internship: a logic specification for a **simulated** digital controller. It includes the truth table, the clock and reset assumptions, and a repeatable validation run.

All data here is fictional or synthetic. This is a practice case, not a client project.

## Result

```
out = (NOT reset) AND enable AND input_a AND input_b
```

| `reset` | `enable` | `input_a` | `input_b` | `out` | Mode |
|---|---|---|---|---|---|
| 1 | - | - | - | 0 | RESET |
| 0 | 0 | - | - | 0 | DISABLED |
| 0 | 1 | 0 | - | 0 | ACTIVE |
| 0 | 1 | 1 | 0 | 0 | ACTIVE |
| 0 | 1 | 1 | 1 | **1** | ACTIVE |

`-` means "either value". The full 16-row truth table is in the [logic specification](docs/01-logic-specification.md#truth-table) and in [`output/truth-table.csv`](output/truth-table.csv).

## Validation summary

| Test | Expected | Observed | Result |
|---|---|---|---|
| T01 Normal input | 16 of 16 practice rows match | 16 of 16 match | PASS |
| T02 Missing or empty input | Record rejected, field named | S01 and S02 rejected, field named | PASS |
| T03 Constraint violation | Record rejected, field named | S03 and S04 rejected, field named | PASS |

Evidence: [validation report](docs/03-validation-report.md), [completed template](output/validation-results.csv), [run log](output/validation-log.txt).

## Clock and reset assumptions

- The supplied data has no clock field, so the logic is specified as combinational.
- `reset` is active-high and has priority over every other input.
- `enable = 0` forces the output to 0.
- The data cannot show whether reset is synchronous or asynchronous. The specification proposes a clocked version, marked as not validated.

## Reproduce the check

**Tool:** Python 3.8 or newer. No extra packages.

1. Download or clone this repository.
2. Open a terminal in the repository folder.
3. Run:

   ```
   python src/validate_logic.py
   ```

4. Check that the last line is `OVERALL PASS`. The files in `output/` are rewritten on each run.

## Original-to-output workflow

| Step | Input | Action | Output |
|---|---|---|---|
| 1 | `practice-data.csv`, `data-dictionary.csv` | Read the fields and write the rules | `docs/01-logic-specification.md` |
| 2 | The rules | Generate all 16 combinations | `output/truth-table.csv` |
| 3 | `practice-data.csv` | Compare expected with observed | `output/practice-data-results.csv` |
| 4 | `synthetic-cases.csv` | Check that invalid records are rejected | `output/synthetic-results.csv` |
| 5 | `validation-template.csv` | Fill in the results | `output/validation-results.csv` |

**Changes to the supplied data:** none. The files in `input/original/` are exact copies. Results are written to new files that add the observed value and the pass/fail result.

## Repository contents

```
SWYNEX-Specify-logic/
├── README.md
├── docs/
│   ├── 01-logic-specification.md
│   ├── 02-assumptions-decisions-limitations.md
│   └── 03-validation-report.md
├── input/
│   ├── original/     supplied CSV files, unchanged
│   └── synthetic/    four invalid test records made for this task
├── output/           truth table, results and log written by the script
└── src/
    └── validate_logic.py
```

## Limitations

- The rules were written from the same 16 rows used to check them. The match shows agreement with the data, not independent proof of intent.
- Timing, clock frequency and power-up behavior are not covered.
- The check is a Python model. No Verilog has been written or simulated in this task.

The full list is in [assumptions, decisions and limitations](docs/02-assumptions-decisions-limitations.md).
