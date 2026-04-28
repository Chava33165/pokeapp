from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    pokemon = None
    if request.method == 'POST':
        pokemonNombre = request.form.get('pokemon_name').lower().strip()
        busqueda = requests.get(f'https://pokeapi.co/api/v2/pokemon/{pokemonNombre}')
        if busqueda.ok:
            infoPokemon = busqueda.json()
            artwork = infoPokemon['sprites']['other']['official-artwork']
            pokemon = {
                'name': infoPokemon['name'],
                'image': artwork['front_default'] or infoPokemon['sprites']['front_default'],
                'image_shiny': artwork['front_shiny'] or infoPokemon['sprites']['front_shiny'],
                'height': infoPokemon['height'],
                'weight': infoPokemon['weight'],
                'base_experience': infoPokemon['base_experience'],
                'abilities': [h['ability']['name'] for h in infoPokemon['abilities']],
                'types': [t['type']['name'] for t in infoPokemon['types']],
                'stats': [
                    {'name': s['stat']['name'], 'value': s['base_stat']}
                    for s in infoPokemon['stats']
                ],
                'id': infoPokemon['id'],
            }
        else:
            pokemon = 'no encontrado'
    return render_template('index.html', pokemon=pokemon)

if __name__ == '__main__':
    app.run(debug=True)
