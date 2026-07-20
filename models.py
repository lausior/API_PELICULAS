# Importa la librería psycopg, que permite que Python se comunique con una base de datos PostgreSQL.
import psycopg


# Importa el decorador @dataclass (Una dataclass es una forma sencilla de crear clases cuyos atributos solo almacenan datos)
from dataclasses import dataclass

# Importa la clase datetime, que sirve para trabajar con fechas y horas.
from datetime import datetime

# Importa los datos de configuración necesarios para conectarse a la base de datos.
from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER

# Función que establece una conexión con la base de datos PostgreSQL.
def get_db_connection():
        return psycopg.connect(f"host={DB_HOST} port={DB_PORT} dbname={DB_NAME} user={DB_USER} password={DB_PASSWORD}")


@dataclass# El decorador @dataclass genera automáticamente el constructor (__init__)
# CREACIÓN DE LA CLASE
class Film:
    film_id: int
    title: str
    description: str
    release_year: datetime
    language_id: int
    original_language_id: str
    rental_duration: int
    rental_rate: int 
    length: int
    replacement_cost: int
    rating: str
    last_update: datetime
    special_features: str
    fulltext: str


    # LISTAR TODAS LAS PELÍCULAS
    @staticmethod #indica que el método pertenece a la clase Film, pero no necesita un objeto para ejecutarse
    def list_all():
        with get_db_connection() as conn: #conexión a la DB
            with conn.cursor() as cur: #crea un cursor (objeto que permite ejecutar consultas)
                cur.execute("SELECT * FROM film") #ejecuta la consulta
                rows = cur.fetchall() # recoge los resultados en una tabla
                return [Film(*row) for row in rows] #
    

    # BUSCAR PELÍCULA POR ID
    @staticmethod 
    def get(film_id: int):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM film WHERE film_id = %s", (film_id,))
                row = cur.fetchone()
                if row:
                    return Film(*row)
                else:
                    return None
                
    
    # INSERTAR PELÍCULA
    def save(self):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO film (film_id, title, description, release_year, language_id, original_language_id,
                                      rental_duration, rental_rate, length, replacement_cost, rating, last_update,
                                      special_features, )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (film_id) DO UPDATE SET
                        title = EXCLUDED.title,
                        description = EXCLUDED.description,
                        release_year = EXCLUDED.release_year,
                        language_id = EXCLUDED.language_id,
                        original_language_id = EXCLUDED.original_language_id,
                        rental_duration = EXCLUDED.rental_duration,
                        rental_rate = EXCLUDED.rental_rate,
                        length = EXCLUDED.length,
                        replacement_cost = EXCLUDED.replacement_cost,
                        rating = EXCLUDED.rating,
                        last_update = EXCLUDED.last_update,
                        special_features = EXCLUDED.special_features
                    """,
                    (self.film_id if self.film_id else 'DEFAULT', self.title, self.description, self.release_year, self.language_id, self.original_language_id,
                     self.rental_duration, self.rental_rate, self.length, self.replacement_cost, self.rating, self.last_update, self.special_features)
                )


    # BORRAR PELÍCULA
    def delete(self):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM film WHERE film_id = %s", (self.film_id,))