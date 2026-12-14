"""Compare regenerated Richards outputs against separately archived references."""
import argparse
import json
import re
from decimal import Decimal
from pathlib import Path

import numpy as np
import pandas as pd

SENSITIVITY_TABLES = {
    "tabla_activacion_Nint_L2.txt",
    "tabla_arquitectura_tanh_L2.txt",
    "tabla_arquitectura_gelu_L2.txt",
}


def printed_scientific_values(path):
    return [
        Decimal(mantissa).scaleb(int(exponent))
        for mantissa, exponent in re.findall(
            r"([+-]?\d+(?:\.\d+)?)\s*\\times\s*10\^\{(-?\d+)\}",
            path.read_text(encoding="utf-8"),
        )
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-dir", type=Path, required=True)
    parser.add_argument("--sensitivity-reference", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, default=Path("PINN_results"))
    parser.add_argument("--sensitivity-dir", type=Path, default=Path("results/sensitivity"))
    args = parser.parse_args()
    references = sorted(args.reference_dir.rglob("*.csv"))
    if not references or len({p.name for p in references}) != len(references):
        parser.error("CSV references are missing or have duplicate filenames.")
    expected = json.loads(args.sensitivity_reference.read_text(encoding="utf-8"))
    if set(expected) != SENSITIVITY_TABLES or any(len(v) != 24 for v in expected.values()):
        parser.error("The sensitivity reference must define three tables of 24 values each.")

    errors = []
    for name, entries in expected.items():
        path = args.sensitivity_dir / name
        if not path.is_file():
            errors.append(f"Missing: {path}")
            continue
        want = [Decimal(str(m)).scaleb(int(e)) for m, e in entries]
        got = printed_scientific_values(path)
        if got != want:
            errors.append(f"Printed values differ: {name}")
        else:
            print(f"{name}: all {len(want)} printed values match")

    generated = {}
    for p in args.results_dir.rglob("*.csv"):
        if p.name in generated:
            errors.append(f"Duplicate generated CSV: {p.name}")
        generated[p.name] = p

    for p in references:
        q = generated.get(p.name)
        if q is None:
            errors.append(f"Missing: {p.name}")
            continue
        expected_table, actual_table = pd.read_csv(p), pd.read_csv(q)
        if set(expected_table) != set(actual_table) or len(expected_table) != len(actual_table):
            errors.append(f"Different columns or row count: {p.name}")
            continue
        for column in expected_table:
            x, y = expected_table[column], actual_table[column]
            if pd.api.types.is_numeric_dtype(x) and not pd.api.types.is_bool_dtype(x):
                atol = 2e-7 if p.name == "ResumenExperimentos_robustness_l2_by_seed.csv" and column == "error_rel_l2" else 2e-5
                rtol = 0 if atol == 2e-7 else 1e-5
                same = pd.api.types.is_numeric_dtype(y) and np.allclose(y, x, atol=atol, rtol=rtol, equal_nan=True)
            elif column in {"Archivo", "archivo_checkpoint"}:
                # Only normalize the width token, never the checkpoint identity.
                canonical = lambda v: v.fillna("").str.replace(
                    r"(_L\d+)_d(\d+)(_Nint)", r"\1_N\2\3", regex=True
                )
                same = canonical(x).equals(canonical(y))
            else:
                same = x.fillna("").equals(y.fillna(""))
            if not same:
                errors.append(f"Values differ: {p.name}, {column}")
    for error in errors:
        print(error)
    print(f"Checked {len(references)} CSV references and 3 sensitivity tables; {len(errors)} discrepancies.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
