import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

from FindFunctions import find_user_by_label, get_db_tree, get_db_nodes_names, find_user_ratings, list_all_users, find_person_by_label, list_all_actors, list_all_directors, list_all_movies, list_all_genres, find_movie_by_label, find_relation, find_relation_property

load_dotenv()

class Neo4jConnection:
    # carga inicial de variables de entorno y config de driver
    def __init__(self):
        self.uri = os.getenv("NEO4J_URI")
        self.username = os.getenv("NEO4J_USERNAME")
        self.password = os.getenv("NEO4J_PASSWORD")
        self.database = os.getenv("NEO4J_DATABASE")

        self.validateSettings()

        self.driver = GraphDatabase.driver(
            self.uri,
            auth=(self.username, self.password)
        )

    # Validar existencia de env vars
    def validateSettings(self):
        missing_variables = []

        if not self.uri:
            missing_variables.append("NEO4J_URI")
        if not self.username:
            missing_variables.append("NEO4J_USERNAME")
        if not self.password:
            missing_variables.append("NEO4J_PASSWORD")
        if not self.database:
            missing_variables.append("NEO4J_DATABASE")

        if missing_variables:
            missing_as_text = ", ".join(missing_variables)
            raise ValueError(
                f"Faltan variables de entorno requeridas en el archivo .env: {missing_as_text}"
            )

    def verifyConnection(self):
        self.driver.verify_connectivity()
        print("Conexión exitosa.")

    def getSession(self):
        return self.driver.session(database=self.database)

    def close(self):
        if self.driver is not None:
            self.driver.close()

    def execute_query(self, query, database_=None, **parameters):
        if database_ is None:
            database_ = self.database
        with self.getSession() as session:
            result = session.run(query, **parameters)  # ✅ unpack here
            return result.data()

verifyConnection = Neo4jConnection()
verifyConnection.verifyConnection()

# result_tree = get_db_tree(verifyConnection)
# print("Árbol de la base de datos:", result_tree)

# result_nodes = get_db_nodes_names(verifyConnection)
# print("Nombres de nodos en la base de datos:", result_nodes)

result_person = find_person_by_label(verifyConnection, "name", "Bryan Martinez")
print("Resultado de búsqueda:", result_person)

result_user = find_user_by_label(verifyConnection, "name", "Bamo0507")
print("Resultado de búsqueda:", result_user)

result_ratings = find_user_ratings(verifyConnection, "Bamo0507")
print("Ratings del usuario:", result_ratings)

result_movies = find_movie_by_label(verifyConnection, "title", "Deadpool")
print("Resultado de búsqueda:", result_movies)

result_relation = find_relation(verifyConnection, "User", "name", "Bamo0507", "RATED", "Movie", "title", "Deadpool")
print("Resultado de búsqueda de relación:", result_relation)

result_relation_property = find_relation_property(verifyConnection, "User", "name", "Bamo0507", "RATED", "Movie", "title", "Deadpool", "rating", 5)
print("Valor de la propiedad de la relación:", result_relation_property)

print("Lista de todos los usuarios en la base de datos:", list_all_users(verifyConnection))
print("Lista de todos los actores en la base de datos:", list_all_actors(verifyConnection))
print("Lista de todos los directores en la base de datos:", list_all_directors(verifyConnection))
print("Lista de todas las películas en la base de datos:", list_all_movies(verifyConnection))
print("Lista de todos los géneros en la base de datos:", list_all_genres(verifyConnection))