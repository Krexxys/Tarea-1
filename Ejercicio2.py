#Pseudocodigo
#Alumno Michael Barrios
#Hacer un programa que se pongan en contacto con la API de Pokemon
#Inicio
import requests
url = "https://pokeapi.co/api/v2/pokemon"
respuesta = requests.get(url)

if respuesta.status_code == 200:
    datos = respuesta.json()
    for pokemon in datos["results"]:
        nombre = pokemon["name"]
        if nombre.lower().startswith('b'):
            print(f"Nombre: {nombre} -> [ESPECIAL] {nombre}")
        else:
            print(f"Nombre: {nombre}")
else:
    print("Error: No se pudo obtener la información de la API.")