import requests

url = "https://pokeapi.co/api/v2/pokemon"

respuesta = requests.get(url)
datos = respuesta.json()

print("Lista de Pokémon:")

for pokemon in datos["results"]:
    print(pokemon["name"])