from flask import Flask, jsonify, request
from config import SECRET_KEY
from models import Film

app = Flask(__name__)
app.secret_key = SECRET_KEY


# LISTAR TODAS LAS PELÍCULAS
@app.get("/api/v1/films")
def list_films():
    return jsonify([film.__dict__ for film in Film.list_all()]) # Transforma la tabla en un diccionario y luego en un archivo json


# BÚSQUEDA DE PELÍCULA POR ID
@app.get("/api/v1/films/<film_id>")
def get(film_id):
    film = Film.get(film_id)
    if film:
        return jsonify([film.__dict__])
    else:
        return jsonify({"Error" : "Film not found"}), 404


# INSERTAR PELÍCULA
@app.post("/api/v1/films")
def insert_film():
    data = request.get_json()
    film = Film(**data)
    film.save()
    return jsonify(film.__dict__), 201


# MODIFICAR PELÍCULA
@app.put("/api/v1/films/<film_id>")
def update_film(film_id):
    data = request.get_json()
    film = Film.get(film_id)
    if film:
        for key, value in data.items():
            setattr(film, key, value)
        film.save()
        return jsonify(film.__dict__)
    else:
        return jsonify({'error': 'Film not found'}), 404

# BORRAR PELÍCULA
@app.delete('/api/v1/films/<film_id>')
def delete_film(film_id):
    film = Film.get(film_id)
    if film:
        film.delete()
        return jsonify({'message': 'Film deleted successfully'})
    else:
        return jsonify({'error': 'Film not found'}), 404


