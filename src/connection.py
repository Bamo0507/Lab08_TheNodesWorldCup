import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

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
            result = session.run(query, **parameters)
            return result.data()

verifyConnection = Neo4jConnection()
verifyConnection.verifyConnection()
