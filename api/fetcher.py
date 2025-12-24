import requests

BASE_URL = "https://pokeapi.co/api/v2"


def pokemon_data_collection(name_or_id):
    response = requests.get(
        f"{BASE_URL}/pokemon/{name_or_id}",
        timeout=10
    )
    response.raise_for_status()

    pokemon = response.json()

    image = (
        pokemon.get('sprites', {})
               .get('other', {})
               .get('official-artwork', {})
               .get('front_default')
    )

    return {
        'id': pokemon['id'],
        'name': pokemon['name'],
        'image': image,
        'types': [t['type']['name'] for t in pokemon.get('types', [])],
        'abilities': [h['ability']['name'] for h in pokemon.get('abilities', [])],
    }


def collect_flavor_pokemon(name_or_id):
    response = requests.get(
        f"{BASE_URL}/pokemon-species/{name_or_id}",
        timeout=10
    )
    response.raise_for_status()

    description = response.json()

    for entry in description.get('flavor_text_entries', []):
        if entry.get('language', {}).get('name') == 'en':
            return entry['flavor_text'].replace("\n", " ").replace("\f", " ")

    return None


def fetch_poke_img_bytes(image_url: str):
    if not image_url:
        return None

    response = requests.get(image_url, timeout=10)
    response.raise_for_status()
    return response.content
