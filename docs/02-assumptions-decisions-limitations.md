# Assumptions, decisions and limitations

## Assumptions

These cover points the supplied files leave open.

| ID | Assumption | Basis |
|---|---|---|
| A1 | The logic is combinational. | There is no clock or previous-state field in the data. |
| A2 | Each row is a separate, settled test case, not a step in a time sequence. | The files do not say the row order has meaning. |
| A3 | `reset` is active-high. | T08 and T16 differ only in `reset`; the expected output drops from 1 to 0. |
| A4 | `enable` is active-high. | T04 and T08 differ only in `enable`; the expected output rises from 0 to 1. |
| A5 | `enable = 0` forces the output to 0. It does not hold the previous value. | Follows from A2. See limitation L2. |
| A6 | Every signal is one bit and only 0 and 1 are valid. | These are the only values in the supplied data. |
| A7 | An empty value is an error, not a 0. | The learning guide says not to silently replace missing values. |

## Decisions

| ID | Decision | Reason |
|---|---|---|
| D1 | List all 16 input combinations as well as the short form. | Every line can be traced to one practice record. |
| D2 | Name the output `out`. | The files give only `expected_output`, which is a test value. `output` is a reserved word in Verilog. |
| D3 | Check rules in the order reset, enable, data. | It matches the data and gives every input combination exactly one rule. |
| D4 | Reject a record with a missing or invalid input, even if another input would decide the result. | One simple rule, with no hidden guesses. |
| D5 | Describe a clocked version only as a proposal. | The brief asks for clock assumptions, but the data cannot validate them. |
| D6 | Label added test cases S01–S04 and store them apart from the supplied data. | The brief asks for extra inputs to be clearly labeled as synthetic. |

## Limitations

- **L1. The rules came from the same 16 rows used to check them.** A full match shows the specification agrees with the data. It is not independent proof of the designer's intent.
- **L2. "Disable forces 0" depends on assumption A2.** If the rows were a time sequence, "disable holds the last value" would also match. The only 1 is at T08, and the next row, T09, is already in reset.
- **L3. No timing is covered.** Clock frequency, delay, setup and hold, glitches, synchronous or asynchronous reset, and power-up value are not in the supplied files.
- **L4. No hardware has been simulated.** The check is a Python model of the rules, not Verilog or a circuit.
- **L5. Unknown (X) and high-impedance (Z) signals are not modeled.** They are rejected as invalid test data.

## Question for the mentor

Should `enable = 0` force the output to 0, or hold its previous value once a clock is added? This specification uses "force to 0".
