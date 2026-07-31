import mysql.connector
from mysql.connector import Error


class Connection:

    def __init__(self):

        self.__connection = None

        try:

            self.__connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="0372@mysql",
                database="property_rental_system"
            )

        except Error as error:

            print("Database Connection Error :", error)

    def get_connection(self):

        return self.__connection

    def close_connection(self):

        if self.__connection is not None and self.__connection.is_connected():

            self.__connection.close()