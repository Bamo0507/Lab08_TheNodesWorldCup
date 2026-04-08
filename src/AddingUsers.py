from connection import Neo4jConnection

class AddingUsers:
    def __init__(self):
        self.connection = Neo4jConnection()

    def close(self):
        self.connection.close()