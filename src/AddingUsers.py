from connection import Neo4jConnection
from CreationFunctions import CreationFunctions

class AddingUsers:
    def __init__(self):
        self.connection = Neo4jConnection()
        self.creation = CreationFunctions()

    def close(self):
        self.connection.close()
        self.creation.close()

    def populateGraph(self):
        # ── Películas ──────────────────────────────────────────────
        movies = [
            {
                "title": "Inception", "tmdbId": 27205,
                "released": "2010-07-16T00:00:00", "imdbRating": 8.8,
                "movieId": 10, "year": 2010, "imdbId": 1375666,
                "runtime": 148, "countries": ["United States"],
                "imdbVotes": 2300000, "url": "https://www.imdb.com/title/tt1375666",
                "revenue": 836848102, "plot": "A thief who steals corporate secrets through dream-sharing technology.",
                "poster": "https://example.com/inception.jpg", "budget": 160000000,
                "languages": ["English"],
            },
            {
                "title": "The Dark Knight", "tmdbId": 155,
                "released": "2008-07-18T00:00:00", "imdbRating": 9.0,
                "movieId": 11, "year": 2008, "imdbId": 468569,
                "runtime": 152, "countries": ["United States"],
                "imdbVotes": 2700000, "url": "https://www.imdb.com/title/tt0468569",
                "revenue": 1004558444, "plot": "Batman faces the Joker, a criminal mastermind who wants to plunge Gotham into anarchy.",
                "poster": "https://example.com/darkknight.jpg", "budget": 185000000,
                "languages": ["English"],
            },
            {
                "title": "Interstellar", "tmdbId": 157336,
                "released": "2014-11-07T00:00:00", "imdbRating": 8.6,
                "movieId": 12, "year": 2014, "imdbId": 816692,
                "runtime": 169, "countries": ["United States"],
                "imdbVotes": 1900000, "url": "https://www.imdb.com/title/tt0816692",
                "revenue": 701729206, "plot": "A team of explorers travel through a wormhole in space.",
                "poster": "https://example.com/interstellar.jpg", "budget": 165000000,
                "languages": ["English"],
            },
        ]

        # ── Usuarios ───────────────────────────────────────────────
        users = [
            {"name": "Alice Gomez",   "userId": 101},
            {"name": "Carlos Perez",  "userId": 102},
            {"name": "Maria Lopez",   "userId": 103},
            {"name": "Diego Ramirez", "userId": 104},
            {"name": "Sofia Torres",  "userId": 105},
        ]

        # ── Ratings (cada usuario califica ≥ 2 películas) ──────────
        ratings = [
            {"userId": 101, "movieTitle": "Inception",       "rating": 5},
            {"userId": 101, "movieTitle": "The Dark Knight",  "rating": 4},
            {"userId": 102, "movieTitle": "The Dark Knight",  "rating": 5},
            {"userId": 102, "movieTitle": "Interstellar",     "rating": 4},
            {"userId": 103, "movieTitle": "Inception",        "rating": 3},
            {"userId": 103, "movieTitle": "Interstellar",     "rating": 5},
            {"userId": 104, "movieTitle": "Inception",        "rating": 4},
            {"userId": 104, "movieTitle": "The Dark Knight",  "rating": 3},
            {"userId": 104, "movieTitle": "Interstellar",     "rating": 5},
            {"userId": 105, "movieTitle": "The Dark Knight",  "rating": 4},
            {"userId": 105, "movieTitle": "Interstellar",     "rating": 3},
        ]

        # ── Insertar películas ─────────────────────────────────────
        for m in movies:
            self.creation.createMovieNode(**m)
            print(f"Película creada: {m['title']}")

        # ── Insertar usuarios ──────────────────────────────────────
        for u in users:
            self.creation.createUserNode(**u)
            print(f"Usuario creado: {u['name']} (ID: {u['userId']})")

        # ── Insertar ratings ───────────────────────────────────────
        for r in ratings:
            self.creation.createRatedRelation(**r)
            print(f"Rating creado: userId={r['userId']} → {r['movieTitle']} ({r['rating']}★)")


# ── Ejecución ──────────────────────────────────────────────────────────
adding_users = AddingUsers()
try:
    adding_users.populateGraph()
finally:
    adding_users.close()