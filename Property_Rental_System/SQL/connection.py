import mysql.connector


class Connection:

    def __init__(self): # constructor

        self.__conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="0372@mysql",
            database="Property_Rental_System"
        ) # establish sql connection


    def get_connection(self):

        return self.__conn # means self return it is a private variable