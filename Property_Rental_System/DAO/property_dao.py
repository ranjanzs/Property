
from SQL.connection import Connection
from MODEL.property import Property



class PropertyDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # ==================================
    # SAVE PROPERTY
    # ==================================

    def save(self, property):


        query = """
        INSERT INTO Property
        (
            Owner_ID,
            Property_Name,
            Property_Type,
            Address,
            City,
            State,
            Pincode,
            Monthly_Rent,
            Status
        )

        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """



        cursor = self.__conn.cursor()



        values = (

            property.get_owner_id(),

            property.get_property_name(),

            property.get_property_type(),

            property.get_address(),

            property.get_city(),

            property.get_state(),

            property.get_pincode(),

            property.get_monthly_rent(),

            property.get_status()

        )



        cursor.execute(query, values)


        self.__conn.commit()


        cursor.close()


        print("Property Added Successfully")




    # ==================================
    # VIEW PROPERTY BY ID
    # ==================================

    def find_by_id(self, property_id):


        query = """

        SELECT *

        FROM Property

        WHERE Property_ID=%s

        """



        cursor=self.__conn.cursor()



        cursor.execute(

            query,

            (property_id,)

        )



        data=cursor.fetchone()



        cursor.close()



        return data





    # ==================================
    # VIEW ALL PROPERTY
    # ==================================

    def find_all(self):


        query="""

        SELECT *

        FROM Property

        """



        cursor=self.__conn.cursor()



        cursor.execute(query)



        data=cursor.fetchall()



        cursor.close()



        return data





    # ==================================
    # UPDATE PROPERTY
    # ==================================

    def update(self, property_id, monthly_rent, status):


        query="""

        UPDATE Property

        SET Monthly_Rent=%s,
            Status=%s

        WHERE Property_ID=%s

        """



        cursor=self.__conn.cursor()



        cursor.execute(

            query,

            (

                monthly_rent,

                status,

                property_id

            )

        )



        self.__conn.commit()



        cursor.close()



        print("Property Updated Successfully")





    # ==================================
    # DELETE PROPERTY
    # ==================================

    def delete(self, property_id):


        query="""

        DELETE FROM Property

        WHERE Property_ID=%s

        """



        cursor=self.__conn.cursor()



        cursor.execute(

            query,

            (property_id,)

        )



        self.__conn.commit()



        cursor.close()



        print("Property Deleted Successfully")