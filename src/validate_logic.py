"""Check the Task 1 logic specification against the supplied and synthetic data.

Run from any folder:  python src/validate_logic.py
Needs Python 3.8 or newer. No extra packages.

Reads   input/original/practice-data.csv        (supplied, never modified)
        input/original/validation-template.csv  (supplied, never modified)
        input/synthetic/synthetic-cases.csv     (synthetic, made for this task)
Writes  output/truth-table.csv
        output/practice-data-results.csv
        output/synthetic-results.csv
        output/validation-results.csv           (the completed template)
        output/validation-log.txt
Exit code is 0 if every check passes, 1 otherwise.
"""
import csv
import hashlib
import platform
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL = ROOT / "input" / "original"
SYNTHETIC = ROOT / "input" / "synthetic"
OUTPUT = ROOT / "output"

INPUTS = ["reset", "enable", "input_a", "input_b"]
PRACTICE_FIELDS = ["case_id"] + INPUTS + ["expected_output"]
LOG = []


def log(text=""):
    print(text)
    LOG.append(text)


def specified_output(reset, enable, input_a, input_b):
    """The specified control rules, in priority order."""
    if reset == 1:                      # R1: reset wins
        return 0
    if enable == 0:                     # R2: disabled
        return 0
    return input_a & input_b            # R3: active


def mode(reset, enable):
    return "RESET" if reset else ("ACTIVE" if enable else "DISABLED")


def evaluate(row):
    """Return '0' or '1', or INVALID_... naming the bad fields.

    Values are compared as text exactly as read. Nothing is filled in.
    """
    missing = [f for f in INPUTS if row[f] is None or row[f] == ""]
    if missing:
        return "INVALID_MISSING:" + "+".join(missing)
    bad = [f for f in INPUTS if row[f] not in ("0", "1")]
    if bad:
        return "INVALID_VALUE:" + "+".join(bad)
    return str(specified_output(*(int(row[f]) for f in INPUTS)))


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def inputs_text(row):
    return " ".join("%s=%s" % (f, row[f] if row[f] else "<empty>") for f in INPUTS)


def verdict(ok):
    return "PASS" if ok else "FAIL"


def main():
    OUTPUT.mkdir(exist_ok=True)
    practice_path = ORIGINAL / "practice-data.csv"
    log("SWYNEX Task 1 - Specify logic - validation log")
    log("Python " + platform.python_version())
    log("practice-data.csv sha256 " + hashlib.sha256(practice_path.read_bytes()).hexdigest())

    # 1. Truth table, generated from the rules alone
    table = []
    for r, e, a, b in product((0, 1), repeat=4):
        table.append({"reset": r, "enable": e, "input_a": a, "input_b": b,
                      "mode": mode(r, e), "out": specified_output(r, e, a, b)})
    write_csv(OUTPUT / "truth-table.csv", INPUTS + ["mode", "out"], table)

    # 2. Structure of the supplied data
    log("\n[STRUCTURE] practice-data.csv")
    fields, practice = read_csv(practice_path)
    ids = [row["case_id"] for row in practice]
    combos = {tuple(row[f] for f in INPUTS) for row in practice}
    structure = {
        "field names match the data dictionary": fields == PRACTICE_FIELDS,
        "16 records": len(practice) == 16,
        "case_id present and unique": all(ids) and len(set(ids)) == len(ids),
        "every value is 0 or 1": all(row[f] in ("0", "1") for row in practice for f in PRACTICE_FIELDS[1:]),
        "all 16 input combinations covered": combos == set(product("01", repeat=4)),
    }
    for name, ok in structure.items():
        log("  %s  %s" % (verdict(ok), name))
    structure_ok = all(structure.values())

    # 3. Supplied rows: expected (from file) against observed (from the rules)
    log("\n[PRACTICE] expected_output from file vs observed from specified rules")
    results = []
    for row in practice:
        observed = evaluate(row)
        ok = observed == row["expected_output"]
        results.append(dict(row, observed_output=observed, pass_fail=verdict(ok)))
        log("  %s  %s  expected=%s observed=%s  %s" % (
            row["case_id"], inputs_text(row), row["expected_output"], observed, verdict(ok)))
    write_csv(OUTPUT / "practice-data-results.csv",
              PRACTICE_FIELDS + ["observed_output", "pass_fail"], results)
    matched = sum(r["pass_fail"] == "PASS" for r in results)
    log("  %d of %d rows match" % (matched, len(results)))
    practice_ok = structure_ok and matched == len(results)

    # 4. Synthetic invalid rows
    log("\n[SYNTHETIC] invalid inputs must be rejected, not repaired")
    _, synthetic = read_csv(SYNTHETIC / "synthetic-cases.csv")
    syn_results = []
    for row in synthetic:
        observed = evaluate(row)
        ok = observed == row["expected_result"]
        syn_results.append(dict(row, observed_result=observed, pass_fail=verdict(ok)))
        log("  %s  %s  expected=%s observed=%s  %s" % (
            row["case_id"], inputs_text(row), row["expected_result"], observed, verdict(ok)))
    write_csv(OUTPUT / "synthetic-results.csv", list(syn_results[0]), syn_results)

    # 5. Can this check fail? Remove one signal at a time from the rules.
    log("\n[SENSITIVITY] a rule with one signal ignored must mismatch the data")
    broken = {
        "reset": lambda r, e, a, b: e & a & b,
        "enable": lambda r, e, a, b: (1 - r) & a & b,
        "input_a": lambda r, e, a, b: (1 - r) & e & b,
        "input_b": lambda r, e, a, b: (1 - r) & e & a,
    }
    sensitivity_ok = True
    for signal, rule in broken.items():
        caught = [row["case_id"] for row in practice if structure_ok and
                  str(rule(*(int(row[f]) for f in INPUTS))) != row["expected_output"]]
        sensitivity_ok = sensitivity_ok and bool(caught)
        log("  ignore %-8s mismatches at %s  %s" % (
            signal, ",".join(caught) or "none", "CAUGHT" if caught else "NOT CAUGHT"))

    # 6. Complete the supplied template (its IDs and columns are kept)
    def syn_group(kind):
        rows = [r for r in syn_results if r["test_case"] == kind]
        show = lambda key: "; ".join("%s=%s" % (r["case_id"], r[key]) for r in rows)
        ok = bool(rows) and all(r["pass_fail"] == "PASS" for r in rows)
        return show("expected_result"), show("observed_result"), ok, \
            "output/synthetic-results.csv rows " + ",".join(r["case_id"] for r in rows) + \
            "; output/validation-log.txt [SYNTHETIC]"

    filled = {
        "Normal input": ("16 of 16 practice rows match expected_output",
                         "%d of %d practice rows match expected_output" % (matched, len(results)),
                         practice_ok,
                         "output/practice-data-results.csv; output/validation-log.txt [PRACTICE]"),
        "Missing or empty input": syn_group("Missing or empty input"),
        "Constraint violation": syn_group("Constraint violation"),
    }
    template_fields, template = read_csv(ORIGINAL / "validation-template.csv")
    log("\n[TEMPLATE] validation-template.csv, completed")
    template_ok = True
    for row in template:
        expected, observed, ok, evidence = filled[row["test_case"]]
        row.update(expected=expected, observed=observed, pass_fail=verdict(ok), evidence=evidence)
        template_ok = template_ok and ok
        log("  %s  %s  %s" % (row["test_id"], row["test_case"], verdict(ok)))
    write_csv(OUTPUT / "validation-results.csv", template_fields, template)

    all_ok = template_ok and sensitivity_ok
    log("\nOVERALL " + verdict(all_ok))
    (OUTPUT / "validation-log.txt").write_bytes(("\n".join(LOG) + "\n").encode("utf-8"))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
