# Logic specification

Simulated digital controller, Task 1. All data is fictional practice data.

## Summary

The output is 1 only when the controller is not in reset, is enabled, and both data inputs are 1.

```
out = (NOT reset) AND enable AND input_a AND input_b
```

## Signals

| Signal | Direction | Width | Meaning | Source |
|---|---|---|---|---|
| `reset` | Input | 1 bit | 1 forces the output to 0 | `practice-data.csv` |
| `enable` | Input | 1 bit | 1 lets the data inputs control the output | `practice-data.csv` |
| `input_a` | Input | 1 bit | Data input A | `practice-data.csv` |
| `input_b` | Input | 1 bit | Data input B | `practice-data.csv` |
| `out` | Output | 1 bit | Controller output, compared with `expected_output` | Name chosen here (decision D2) |

`case_id` is a text label for each record. It is not a hardware signal.

**Units:** none. Every signal is a logic level, 0 or 1.

**Parameters:** none. The supplied files define no widths, delays, clock frequency or thresholds.

## Modes

These modes are names for input conditions. They are not stored states.

| Mode | Condition | `out` |
|---|---|---|
| RESET | `reset = 1` | 0 |
| DISABLED | `reset = 0`, `enable = 0` | 0 |
| ACTIVE | `reset = 0`, `enable = 1` | `input_a AND input_b` |

## Control rules, in priority order

| Rule | Condition | Result | Rows that show it |
|---|---|---|---|
| R1 | `reset = 1` | `out = 0`, whatever the other inputs are | T09–T16 |
| R2 | `reset = 0` and `enable = 0` | `out = 0`, whatever the data inputs are | T01–T04 |
| R3 | `reset = 0` and `enable = 1` | `out = input_a AND input_b` | T05–T08 |
| R4 | Any input is empty or not 0/1 | Reject the record and name the field; no output is calculated | S01–S04 (synthetic) |

R4 is a data-checking rule for test records. It is not controller hardware.

## Truth table

| Case | `reset` | `enable` | `input_a` | `input_b` | Mode | `out` |
|---|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | DISABLED | 0 |
| T02 | 0 | 0 | 0 | 1 | DISABLED | 0 |
| T03 | 0 | 0 | 1 | 0 | DISABLED | 0 |
| T04 | 0 | 0 | 1 | 1 | DISABLED | 0 |
| T05 | 0 | 1 | 0 | 0 | ACTIVE | 0 |
| T06 | 0 | 1 | 0 | 1 | ACTIVE | 0 |
| T07 | 0 | 1 | 1 | 0 | ACTIVE | 0 |
| **T08** | **0** | **1** | **1** | **1** | **ACTIVE** | **1** |
| T09 | 1 | 0 | 0 | 0 | RESET | 0 |
| T10 | 1 | 0 | 0 | 1 | RESET | 0 |
| T11 | 1 | 0 | 1 | 0 | RESET | 0 |
| T12 | 1 | 0 | 1 | 1 | RESET | 0 |
| T13 | 1 | 1 | 0 | 0 | RESET | 0 |
| T14 | 1 | 1 | 0 | 1 | RESET | 0 |
| T15 | 1 | 1 | 1 | 0 | RESET | 0 |
| T16 | 1 | 1 | 1 | 1 | RESET | 0 |

The same table in short form, where `-` means "either value":

| `reset` | `enable` | `input_a` | `input_b` | `out` |
|---|---|---|---|---|
| 1 | - | - | - | 0 |
| 0 | 0 | - | - | 0 |
| 0 | 1 | 0 | - | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

## Clock and reset

| Topic | Specification for this task |
|---|---|
| Clock | None. The supplied data has no clock field, so the logic is combinational. |
| Reset polarity | Active-high: `reset = 1` forces 0. |
| Reset priority | Highest. T16 has every other input at 1 and still expects 0. |
| Reset timing | Not defined by the data. With no clock, synchronous and asynchronous reset cannot be told apart. |

**State-transition table:** not applicable, because this specification stores no state.

**If a later design adds a clock,** the proposed starting point is below. It is an assumption for review and has not been validated here.

- `out` is a register updated on the rising edge of the clock.
- The value loaded is the `out` value from the truth table, including 0 when `enable = 0`.
- Reset is synchronous and active-high.
- `out` is unknown after power-up until the first rising edge with `reset = 1`.
