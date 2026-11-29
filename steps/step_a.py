"""Step A – Rohdaten erzeugen.

Erzeugt einen einfachen DataFrame als Ausgangspunkt für die Pipeline.
"""

import pandas as pd

from homelab.transform import Output, transform


@transform(result=Output("datasets/step_a"))
def step_a(result):
    df = pd.DataFrame({"value": [10, 20, 30]})
    result.write_dataframe(df)
