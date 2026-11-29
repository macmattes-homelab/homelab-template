# Beispiel-Step — auskommentiert damit er nicht vom Pipeline-Scanner ausgeführt wird.
# Kopieren, umbenennen und anpassen für eigene Steps.

# import polars as pl
# from homelab.transform import Input, Output, transform
#
#
# @transform(
#     rohdaten=Input("raw/meine_daten", fmt="delta"),
#     ergebnis=Output("processed/meine_daten", fmt="delta"),
#     # Optional: Storage pro Input/Output übersteuern (sonst ENV-Default):
#     #   storage="minio" | "seaweedfs" | "seafile" | "postgres" | "local"
#     #   "postgres" erzwingt automatisch fmt="sql"
#     # remote=Input("raw/extern", storage="seaweedfs"),
#     # gespiegelt=Output("processed/mirror", storage="seaweedfs"),
# )
# def step_example(rohdaten, ergebnis):
#     df = rohdaten.dataframe()       # als Polars DataFrame einlesen
#     # df = rohdaten.pandas()        # alternativ als Pandas DataFrame
#     #
#     # ... Transformation hier ...
#     #
#     ergebnis.write_dataframe(df)    # Ergebnis wegschreiben (pandas/polars/arrow)
