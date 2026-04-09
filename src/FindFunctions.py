from connection import Neo4jConnection

def get_db_tree(driver):
    query = "MATCH (n) OPTIONAL MATCH (n)-[r]->(m) RETURN n, r, m"
    records = driver.execute_query(query)
    return records

def get_db_nodes_names(driver):
    query = "MATCH (n) RETURN DISTINCT labels(n) AS labels"
    records = driver.execute_query(query)
    return [record["labels"] for record in records]


def find_person_by_label(driver, label, value):
    query = f"MATCH (n:Person {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records

def find_user_by_label(driver, label, value):
    query = f"MATCH (n:User {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records

def find_actor_by_label(driver, label, value):
    query = f"MATCH (n:Actor {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records

def find_director_by_label(driver, label, value):
    query = f"MATCH (n:Director {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records
    
def find_movie_by_label(driver, label, value):
    query = f"MATCH (n:Movie {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records

def find_genre_by_label(driver, label, value):
    query = f"MATCH (n:Genre {{{label}: $value}}) RETURN n"
    records = driver.execute_query(query, value=value)
    return records

def find_relation(driver, start_node, start_label, start_value, relation_type, end_node, end_label, end_value):
    query = f"""
    MATCH (a:{start_node} {{{start_label.lower()}: $start_value}})-[r:{relation_type}]->(b:{end_node} {{{end_label.lower()}: $end_value}})
    RETURN type(r) AS relation_type, properties(r) AS relation_properties
    """
    records = driver.execute_query(query, start_value=start_value, end_value=end_value)
    return records

def find_relation_property(driver, start_node, start_label, start_value, relation_type, end_node, end_label, end_value, property_key, property_value):
    query = f"""
    MATCH (a:{start_node} {{{start_label.lower()}: $start_value}})-[r:{relation_type} {{{property_key}: $property_value}}]->(b:{end_node} {{{end_label.lower()}: $end_value}})
    RETURN r.{property_key} AS property_value
    """
    records = driver.execute_query(query, start_value=start_value, end_value=end_value, property_value=property_value)
    return records

def find_relations_by_type(driver, relation_type):
    query = f"""
    MATCH ()-[r:{relation_type}]->()
    RETURN r, properties(r) AS relation_properties
    """
    records = driver.execute_query(query)
    return records

def find_relations_by_property(driver, relation_type, property_key, property_value):
    query = f"""
    MATCH ()-[r:{relation_type} {{{property_key}: $property_value}}]->()
    RETURN r, properties(r) AS relation_properties
    """
    records = driver.execute_query(query, property_value=property_value)
    return records

def find_user_ratings(driver, user_name):
    query = f"""
    MATCH (u:User {{name: $user_name}})-[r:RATED]->(m:Movie)
    RETURN u.name AS user_name, m.title AS movie_title, r.rating AS rating, r.timestamp AS timestamp
    """
    records = driver.execute_query(query, user_name=user_name)
    return records

def list_all_users(driver):
    query = "MATCH (u:User) RETURN u.name AS name"
    records = driver.execute_query(query)
    return [record["name"] for record in records]

def list_all_movies(driver):
    query = "MATCH (m:Movie) RETURN m.title AS title"
    records = driver.execute_query(query)
    return [record["title"] for record in records]

def list_all_genres(driver):
    query = "MATCH (g:Genre) RETURN g.name AS name"
    records = driver.execute_query(query)
    return [record["name"] for record in records]

def list_all_actors(driver):
    query = "MATCH (a:Actor) RETURN a.name AS name"
    records = driver.execute_query(query)
    return [record["name"] for record in records]

def list_all_directors(driver):
    query = "MATCH (d:Director) RETURN d.name AS name"
    records = driver.execute_query(query)
    return [record["name"] for record in records]

def format_node_result(records, key="n"):
    if not records:
        return []
    return [record[key] for record in records if key in record]


def format_simple_list(title, values):
    print(f"\n{title}:")
    for value in values:
        print(f"{value}")

# Prueba de Funciones
connection = Neo4jConnection()
connection.verifyConnection()

result_person = find_person_by_label(connection, "name", "Bryan Martinez")
print("\nPerson encontrado:", format_node_result(result_person))

result_user = find_user_by_label(connection, "name", "Bamo0507")
print("\nUser encontrado:", format_node_result(result_user))

result_ratings = find_user_ratings(connection, "Bamo0507")
print("\nRatings del usuario:")
for rating in result_ratings:
    print(rating)

result_movies = find_movie_by_label(connection, "title", "Deadpool")
print("\nMovie encontrada:", format_node_result(result_movies))

result_relation = find_relation(connection, "User", "name", "Bamo0507", "RATED", "Movie", "title", "Deadpool")
print("\nRelación encontrada:")
for relation in result_relation:
    print(relation)

result_relation_property = find_relation_property(connection, "User", "name", "Bamo0507", "RATED", "Movie", "title", "Deadpool", "rating", 5)
print("\nValor de la propiedad de la relación:", result_relation_property)

format_simple_list("Lista de todos los usuarios en la base de datos", list_all_users(connection))
format_simple_list("Lista de todos los actores en la base de datos", list_all_actors(connection))
format_simple_list("Lista de todos los directores en la base de datos", list_all_directors(connection))
format_simple_list("Lista de todas las películas en la base de datos", list_all_movies(connection))
format_simple_list("Lista de todos los géneros en la base de datos", list_all_genres(connection))

connection.close()