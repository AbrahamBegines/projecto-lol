from flask import Flask, render_template, request, abort
import json
import os

app = Flask(__name__)

# Función para cargar los datos
def load_data():
    filepath = os.path.join(app.root_path, 'data', 'champions.json')
    with open(filepath, 'r', encoding='utf-8') as file:
        return json.load(file)

@app.route('/')
def index():
    # Página principal con el logo
    return render_template('index.html')

@app.route('/champions', methods=['GET'])
def list_champions():
    data = load_data()
    
    # Extraer roles dinámicamente para el <select>
    roles = sorted(list(set(champ['role'] for champ in data)))
    
    # Obtener parámetros de búsqueda del formulario (persistencia)
    search_query = request.args.get('search', '').strip().lower()
    role_query = request.args.get('role', '')
    order_query = request.args.get('order', 'asc')
    
    filtered_data = []
    
    # Filtrado por búsqueda parcial y rol
    for champ in data:
        match_name = search_query in champ['name'].lower()
        match_role = (role_query == '') or (champ['role'] == role_query)
        
        if match_name and match_role:
            filtered_data.append(champ)
            
    # Ordenación por nombre
    if order_query == 'desc':
        filtered_data.sort(key=lambda x: x['name'], reverse=True)
    else:
        filtered_data.sort(key=lambda x: x['name'], reverse=False)

    return render_template('champions.html', 
                           champions=filtered_data, 
                           roles=roles,
                           current_search=search_query,
                           current_role=role_query,
                           current_order=order_query)

@app.route('/champion/<id>')
def detail(id):
    data = load_data()
    # Buscar el campeón por ID
    champion = next((c for c in data if c['id'] == id), None)
    
    if not champion:
        abort(404) # Devolver error 404 si no existe
        
    return render_template('detail.html', champion=champion)

if __name__ == '__main__':
    app.run(debug=True)