from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        pokemon_name = request.form['pokemon_name'].lower()
        url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_name}'
        
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            
            moves = [move['move']['name'] for move in data['moves']]
            types = [t['type']['name'] for t in data['types']]
            
            images = {
                'front_1': data['sprites']['front_default'],
                'front_2': data['sprites']['front_shiny'],
                'back_1': data['sprites']['back_default'],
                'back_2': data['sprites']['back_shiny']
            }
            
            return render_template('pokemon.html', 
                                   name=pokemon_name.capitalize(), 
                                   moves=moves, 
                                   types=types, 
                                   images=images)
        else:
            return render_template('index.html', error="Pokémon no encontrado. Intenta de nuevo.")
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)