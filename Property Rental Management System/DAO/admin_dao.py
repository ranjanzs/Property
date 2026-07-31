# Firstly connect the database : 

from DATABASE.connection import Connection


class AdminDAO:

    def __init__(self):

        db = Connection()

        self.__connection = db.get_connection() # default synatx

        self.__cursor = self.__connection.cursor() # syntax


    def login(self, username, password):

        query = "SELECT * FROM admin WHERE username=%s AND password=%s"

        values = (username,password)

        self.__cursor.execute(query,values)

        admin = self.__cursor.fetchone()

        return admin