import json
import pandas as pd

with open('./data/processed/clausura_2024_limpio.json', 'r', encoding='utf-8') as archivo:

    equipos = json.load(archivo)

df = pd.DataFrame(equipos)

df["score_global"] = (
    (df["puntos"] * 2)
    + df["diferencia_goles"]
    + df["score_tendencia"]
)

print(
    df[
        [
            "equipo",
            "puntos",
            "diferencia_goles",
            "score_tendencia",
            "score_global"
        ]
    ]
    .sort_values(
        by="score_global",
        ascending=False
    )
)
