import json

with open("./data/raw/clausura_2024.json", "r", encoding="utf-8") as archivo:
    clausura_2024 = json.load(archivo)

equipos_limpios = []

for equipo in clausura_2024:
    forma = equipo["form"]
    score_tendencia = 0
    for letra in forma:
        if letra == "W":
            score_tendencia += 3
        elif letra == "D":
            score_tendencia += 1
        
    equipos_limpios.append({
        "equipo": equipo["team"]["name"],
        "puntos": equipo["points"],
        "diferencia_goles": equipo["goalsDiff"],
        "forma": equipo["form"],
        "score_tendencia": score_tendencia,
        "partidos_ganados": equipo["all"]["win"],
        "partidos_empatados": equipo["all"]["draw"],
        "partidos_perdidos": equipo["all"]["lose"],
        "goles_favor": equipo["all"]["goals"]["for"],
        "goles_contra": equipo["all"]["goals"]["against"],
    })

with open("./data/processed/clausura_2024_limpio.json", "w", encoding="utf-8") as archivo:
    json.dump(equipos_limpios, archivo, indent=2, ensure_ascii=False)
    print("Archivo 'clausura_2024_limpio.json' creado con éxito.")