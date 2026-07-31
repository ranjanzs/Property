from SQL.connection import Connection
from MODEL.rent import Rent



class RentDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # =========================
    # ADD RENT
    # =========================

    def save(self, rent):


        query = """

        INSERT INTO Rent
        (
            Tenant_ID,
            Rent_Month,
            Rent_Year,
            Amount,
            Due_Date,
            Payment_Date,
            Payment_Status
        )

        VALUES(%s,%s,%s,%s,%s,%s,%s)

        """



        cursor=self.__conn.cursor()



        values=(

            rent.get_tenant_id(),

            rent.get_rent_month(),

            rent.get_rent_year(),

            rent.get_amount(),

            rent.get_due_date(),

            rent.get_payment_date(),

            rent.get_payment_status()

        )



        cursor.execute(query,values)


        self.__conn.commit()


        cursor.close()





    # =========================
    # GET ALL RENT
    # =========================

    def find_all(self):


        query="""

        SELECT

        Rent_ID,
        Tenant_ID,
        Rent_Month,
        Rent_Year,
        Amount,
        Due_Date,
        Payment_Date,
        Payment_Status

        FROM Rent

        """



        cursor=self.__conn.cursor()


        cursor.execute(query)



        data=cursor.fetchall()



        cursor.close()



        return data