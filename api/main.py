import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url= f"{base_url}/pokemon/{pokemon_name}"
    res= requests.get(url)
    if res.status_code==200:
        print('successful')
        data= res.json()
        return data
    else:
        print('faild')



pokemon_name="pikachu"


pok_info= get_pokemon_info(pokemon_name)

if pok_info:
 print(f'{pok_info['name'] }, {pok_info['height']}')
 for i in pok_info['abilities']:
    print(f'abilities: {i['ability']['name']}')