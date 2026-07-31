from SQL.connection import Connection
from MODEL.tenant import Tenant



class TenantDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # =========================
    # ADD TENANT
    # =========================

    def save(self, tenant):


        query = """

        INSERT INTO Tenant
        (
            Property_ID,
            Tenant_Name,
            Phone,
            Email,
            Aadhar_No,
            Occupation,
            Move_In_Date,
            Move_Out_Date,
            Status
        )

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)

        """



        cursor=self.__conn.cursor()



        values=(

            tenant.get_property_id(),

            tenant.get_tenant_name(),

            tenant.get_phone(),

            tenant.get_email(),

            tenant.get_aadhar_no(),

            tenant.get_occupation(),

            tenant.get_move_in_date(),

            tenant.get_move_out_date(),

            tenant.get_status()

        )



        cursor.execute(query,values)


        self.__conn.commit()


        cursor.close()




    # =========================
    # GET ALL TENANT
    # =========================

    def find_all(self):


        query="""

        SELECT

        Tenant_ID,
        Property_ID,
        Tenant_Name,
        Phone,
        Email,
        Occupation,
        Move_In_Date,
        Status

        FROM Tenant

        """



        cursor=self.__conn.cursor()


        cursor.execute(query)



        data=cursor.fetchall()



        cursor.close()



        return data