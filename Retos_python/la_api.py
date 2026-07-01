
#import requests

#url = "https://pokeapi.co/api/v2/pokemon/?offset=150&limit=150"

#response = requests.get(url=url)

#text_results = response.json()["results"]

#for index, pokemon in enumerate (text_results):
   # print(f"{index+1}", pokemon["name"])#

import requests
import json

URL = "https://pokeapi.co/api/v2/pokemon/150"

response = requests.get(URL)
pokemon = json.loads(response.text)
nombre = pokemon.get('name').capitalize()

print("Mi pokemon favorito es de la primera generacion es " + nombre)


