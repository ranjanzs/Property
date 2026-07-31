from SQL.connection import Connection
from MODEL.admin import Admin



class AdminDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # =========================
    # CREATE ADMIN
    # =========================

    def save(self, admin):


        query = """
        INSERT INTO Admin
        (Username, Password, Full_Name, Email, Phone, Role)

        VALUES (%s,%s,%s,%s,%s,%s)
        """


        cursor = self.__conn.cursor()



        values = (

            admin.get_username(),

            admin.get_password(),

            admin.get_full_name(),

            admin.get_email(),

            admin.get_phone(),

            admin.get_role()

        )


        cursor.execute(query, values)


        self.__conn.commit()


        cursor.close()


        print("Admin Added Successfully")



    # =========================
    # ADMIN LOGIN
    # =========================

    def login(self, username, password):


        query = """
        SELECT *
        FROM Admin
        WHERE Username=%s
        AND Password=%s
        """


        cursor = self.__conn.cursor()


        cursor.execute(

            query,

            (
                username,
                password
            )

        )


        admin = cursor.fetchone()


        cursor.close()


        return admin