# This script explores the data from the api-football.com
import requests
from dotenv import load_dotenv
import os
import json

load_dotenv()
# Variable to store the API key from the environment variables
api_key = os.getenv("API_FOOTBALL_KEY")

headers = {"x-apisports-key": api_key}

respuesta = requests.get(
    "https://v3.football.api-sports.io/standings?season=2024&league=239",
    headers=headers)

datos = respuesta.json()
 # JSON file review
stadings = datos["response"][0]["league"]["standings"]
print(len(stadings))

# tables exist in the JSON
for table in datos["response"][0]["league"]["standings"]:
    print(table[0]["group"])

# table data: Primera A: Clausura 2024
for table in datos["response"][0]["league"]["standings"]:
    if table[0]["group"] == "Primera A: Clausura":
        clausura_2024 = table
        with open("clausura_2024.json", "w", encoding="utf-8") as archivo:
            json.dump(clausura_2024, archivo, indent=2, ensure_ascii=False)
            print("Archivo 'clausura_2024.json' creado con éxito.")

"""
with open("league.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=2, ensure_ascii=False)
    print("Archivo 'league.json' creado con éxito.")

# loop to find league id
for liga in datos["response"]:

    if liga["country"]["name"] == "Colombia":

        print(liga["league"]["id"])
        print(liga["league"]["name"])
        print("--------------")
"""
"""
with open("datos.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=2, ensure_ascii=False)
    print("Archivo 'datos.json' creado con éxito.")
"""

#Imprimir el código de estado de la respuesta
#print(respuesta.status_code)

#imprimir el contenido de la respuesta en formato JSON
#datos = respuesta.json()

#imprimir el tipo de datos de la respuesta
#print(type(datos))

#imprimir las llaves del diccionario de la respuesta
#print(datos.keys())

#imprimir el primer elemento de la lista de la respuesta
#print(datos["response"][0])