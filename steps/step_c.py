"""Step C – Konsistenz-Report.

Vergleicht die Rohdaten (Step A) mit den transformierten Daten (Step B)
und schreibt einen Konsistenz-Report.
"""

import polars as pl

from homelab.transform import Input, Output, transform


@transform(
    original=Input("datasets/step_a"),
    transformed=Input("datasets/step_b"),
    summary=Output("datasets/step_report"),
)
def step_c(original, transformed, summary):
    df_orig = original.dataframe()
    df_trans = transformed.dataframe()
    consistent = (df_trans["value_scaled"] == df_orig["value"] * 2).all()
    summary.write_dataframe(pl.DataFrame({"step_c_consistent": [bool(consistent)]}))
