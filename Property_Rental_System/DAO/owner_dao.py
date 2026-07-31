from SQL.connection import Connection
from MODEL.owner import Owner



class OwnerDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # =========================
    # ADD OWNER
    # =========================

    def save(self, owner):


        query = """

        INSERT INTO Owner
        (
            Owner_Name,
            Phone,
            Email,
            Address,
            Aadhar_No
        )

        VALUES(%s,%s,%s,%s,%s)

        """



        cursor = self.__conn.cursor()



        values = (

            owner.get_owner_name(),

            owner.get_phone(),

            owner.get_email(),

            owner.get_address(),

            owner.get_aadhar_no()

        )



        cursor.execute(query, values)


        self.__conn.commit()


        cursor.close()





    # =========================
    # GET ALL OWNER
    # =========================

    def find_all(self):


        query = """

        SELECT
        Owner_ID,
        Owner_Name,
        Phone,
        Email,
        Address,
        Aadhar_No

        FROM Owner

        """



        cursor=self.__conn.cursor()


        cursor.execute(query)



        data=cursor.fetchall()



        cursor.close()



        return data