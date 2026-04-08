from enum import Enum
from connection import Neo4jConnection


class PersonRole(Enum):
    ACTOR = "Actor"
    DIRECTOR = "Director"


class CreationFunctions:
    def __init__(self):
        self.connection = Neo4jConnection()

    def close(self):
        self.connection.close()

    def executeQuery(self, query, parameters=None):
        if parameters is None:
            parameters = {}

        with self.connection.getSession() as session:
            result = session.run(query, parameters)
            return result

    def createPersonNode(
        self,
        person_roles,
        name,
        tmdbId,
        born,
        died,
        bornIn,
        url,
        imdbId,
        bio,
        poster,
    ):
        labels = ["Person"]

        for role in person_roles:
            labels.append(role.value)

        labels_text = ":".join(labels)

        query = f"""
        MERGE (p:{labels_text} {{
            tmdbId: $tmdbId
        }})
        SET p.name = $name,
            p.born = $born,
            p.died = $died,
            p.bornIn = $bornIn,
            p.url = $url,
            p.imdbId = $imdbId,
            p.bio = $bio,
            p.poster = $poster
        RETURN p
        """

        parameters = {
            "name": name,
            "tmdbId": tmdbId,
            "born": born,
            "died": died,
            "bornIn": bornIn,
            "url": url,
            "imdbId": imdbId,
            "bio": bio,
            "poster": poster,
        }

        return self.executeQuery(query, parameters)

    def createUserNode(self, name, userId):
        query = """
        MERGE (u:User {
            userId: $userId,
            name: $name
        })
        RETURN u
        """

        parameters = {
            "name": name,
            "userId": userId,
        }

        return self.executeQuery(query, parameters)

    def createMovieNode(
        self,
        title,
        tmdbId,
        released,
        imdbRating,
        movieId,
        year,
        imdbId,
        runtime,
        countries,
        imdbVotes,
        url,
        revenue,
        plot,
        poster,
        budget,
        languages,
    ):
        if imdbRating < 0 or imdbRating > 10:
            raise ValueError("imdbRating debe estar entre 0 y 10.")

        query = """
        MERGE (m:Movie {
            tmdbId: $tmdbId,
            title: $title,
            released: $released,
            imdbRating: $imdbRating,
            movieId: $movieId,
            year: $year,
            imdbId: $imdbId,
            runtime: $runtime,
            countries: $countries,
            imdbVotes: $imdbVotes,
            url: $url,
            revenue: $revenue,
            plot: $plot,
            poster: $poster,
            budget: $budget,
            languages: $languages
        })
        RETURN m
        """

        parameters = {
            "title": title,
            "tmdbId": tmdbId,
            "released": released,
            "imdbRating": imdbRating,
            "movieId": movieId,
            "year": year,
            "imdbId": imdbId,
            "runtime": runtime,
            "countries": countries,
            "imdbVotes": imdbVotes,
            "url": url,
            "revenue": revenue,
            "plot": plot,
            "poster": poster,
            "budget": budget,
            "languages": languages,
        }

        return self.executeQuery(query, parameters)

    def createGenreNode(self, name):
        query = """
        MERGE (g:Genre {
            name: $name
        })
        RETURN g
        """

        parameters = {
            "name": name,
        }

        return self.executeQuery(query, parameters)

    def createActedInRelation(self, personName, movieTitle, role):
        query = """
        MATCH (p:Person:Actor)
        WHERE p.name = $personName
        MATCH (m:Movie)
        WHERE m.title = $movieTitle
        MERGE (p)-[r:ACTED_IN {
            role: $role
        }]->(m)
        RETURN p, r, m
        """

        parameters = {
            "personName": personName,
            "movieTitle": movieTitle,
            "role": role,
        }

        return self.executeQuery(query, parameters)

    def createDirectedRelation(self, personName, movieTitle, role):
        query = """
        MATCH (p:Person:Director)
        WHERE p.name = $personName
        MATCH (m:Movie)
        WHERE m.title = $movieTitle
        MERGE (p)-[r:DIRECTED {
            role: $role
        }]->(m)
        RETURN p, r, m
        """

        parameters = {
            "personName": personName,
            "movieTitle": movieTitle,
            "role": role,
        }

        return self.executeQuery(query, parameters)

    def createRatedRelation(self, userId, movieTitle, rating):
        if rating < 0 or rating > 5:
            raise ValueError("rating debe estar entre 0 y 5.")

        query = """
        MATCH (u:User)
        WHERE u.userId = $userId
        MATCH (m:Movie)
        WHERE m.title = $movieTitle
        MERGE (u)-[r:RATED]->(m)
        SET r.rating = $rating,
            r.timestamp = datetime()
        RETURN u, r, m
        """

        parameters = {
            "userId": userId,
            "movieTitle": movieTitle,
            "rating": rating,
        }

        return self.executeQuery(query, parameters)

    def createGenreRelation(self, movieTitle, genreName):
        query = """
        MATCH (m:Movie)
        WHERE m.title = $movieTitle
        MATCH (g:Genre)
        WHERE g.name = $genreName
        MERGE (m)-[r:IN_GENRE]->(g)
        RETURN m, r, g
        """

        parameters = {
            "movieTitle": movieTitle,
            "genreName": genreName,
        }

        return self.executeQuery(query, parameters)

 
# Llamadas de prueba como evidencia
creation_functions = CreationFunctions()

try:
    creation_functions.createPersonNode(
    person_roles=[PersonRole.ACTOR, PersonRole.DIRECTOR],
    name="Bryan Martinez",
        tmdbId=7,
        born="2005-07-05T10:30:00",
        died="2026-04-08T14:00:00",
        bornIn="Guatemala",
        url="https://example.com",
        imdbId=135,
        bio="Primera prueba de creacion de nodo persona.",
        poster="https://example.com/poster.jpg",
    )
    print("Nodo Person creado.")

    creation_functions.createUserNode(
        name="Bamo0507",
        userId=8,
    )
    print("Nodo User creado.")

    creation_functions.createMovieNode(
        title="Deadpool",
        tmdbId=293660,
        released="2016-02-12T00:00:00",
        imdbRating=8.0,
        movieId=1,
        year=2016,
        imdbId=1431045,
        runtime=108,
        countries=["United States"],
        imdbVotes=1100000,
        url="https://www.deadpool.com",
        revenue=782612155,
        plot="Wade Wilson gains accelerated healing powers and adopts the alter ego Deadpool.",
        poster="https://example.com/deadpool.jpg",
        budget=58000000,
        languages=["English"],
    )
    print("Nodo Movie creado.")

    creation_functions.createGenreNode(
        name="Action",
    )
    print("Nodo Genre creado.")

    creation_functions.createActedInRelation(
        personName="Bryan Martinez",
        movieTitle="Deadpool",
        role="extra uno",
    )
    print("Relacion ACTED_IN creada.")

    creation_functions.createDirectedRelation(
        personName="Bryan Martinez",
        movieTitle="Deadpool",
        role="director secundario",
    )
    print("Relacion DIRECTED creada.")

    creation_functions.createRatedRelation(
        userId=8,
        movieTitle="Deadpool",
        rating=5,
    )
    print("Relacion RATED creada.")

    creation_functions.createGenreRelation(
        movieTitle="Deadpool",
        genreName="Action",
    )
    print("Relacion IN_GENRE creada.")
finally:
    creation_functions.close()
    
