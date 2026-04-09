from CreationFunctions import CreationFunctions, PersonRole


class CompleteGraph:
    def __init__(self):
        self.creation = CreationFunctions()

    def close(self):
        self.creation.close()

    def buildGraph(self):
        self.creation.createPersonNode(
            person_roles=[PersonRole.ACTOR, PersonRole.DIRECTOR],
            name="Bryan Martinez",
            tmdbId=7,
            born="2005-07-05T10:30:00",
            died="2026-04-08T14:00:00",
            bornIn="Guatemala",
            url="https://example.com/bryan",
            imdbId=135,
            bio="Persona con rol de actor y director.",
            poster="https://example.com/bryan.jpg",
        )

        self.creation.createPersonNode(
            person_roles=[PersonRole.ACTOR],
            name="Ryan Reynolds",
            tmdbId=10859,
            born="1976-10-23T00:00:00",
            died="2026-04-08T14:00:00",
            bornIn="Canada",
            url="https://example.com/ryan",
            imdbId=420,
            bio="Actor principal de Deadpool.",
            poster="https://example.com/ryan.jpg",
        )

        self.creation.createPersonNode(
            person_roles=[PersonRole.DIRECTOR],
            name="Tim Miller",
            tmdbId=56701,
            born="1964-10-05T00:00:00",
            died="2026-04-08T14:00:00",
            bornIn="United States",
            url="https://example.com/tim",
            imdbId=1783265,
            bio="Director principal de Deadpool.",
            poster="https://example.com/tim.jpg",
        )

        self.creation.createMovieNode(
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

        self.creation.createGenreNode(
            name="Action"
        )

        self.creation.createUserNode(
            name="Bamo0507",
            userId=8
        )

        self.creation.createActedInRelation(
            personName="Bryan Martinez",
            movieTitle="Deadpool",
            role="extra uno"
        )

        self.creation.createDirectedRelation(
            personName="Bryan Martinez",
            movieTitle="Deadpool",
            role="director secundario"
        )

        self.creation.createActedInRelation(
            personName="Ryan Reynolds",
            movieTitle="Deadpool",
            role="Wade Wilson / Deadpool"
        )

        self.creation.createDirectedRelation(
            personName="Tim Miller",
            movieTitle="Deadpool",
            role="director principal"
        )

        self.creation.createRatedRelation(
            userId=8,
            movieTitle="Deadpool",
            rating=5
        )

        self.creation.createGenreRelation(
            movieTitle="Deadpool",
            genreName="Action"
        )


complete_graph = CompleteGraph()

try:
    complete_graph.buildGraph()
    print("Grafo completo creado correctamente.")
finally:
    complete_graph.close()