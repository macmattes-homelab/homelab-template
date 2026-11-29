"""Step B – Transformation.

Liest die Rohdaten aus Step A und skaliert die Werte.
"""

import polars as pl

from homelab.transform import Input, Output, transform


@transform(source=Input("datasets/step_a"), result=Output("datasets/step_b"))
def step_b(source, result):
    df = source.dataframe()
    df = df.with_columns((pl.col("value") * 2).alias("value_scaled"))
    result.write_dataframe(df)
