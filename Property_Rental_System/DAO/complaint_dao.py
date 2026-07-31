

from SQL.connection import Connection
from MODEL.complaint import Complaint



class ComplaintDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # =========================
    # ADD COMPLAINT
    # =========================

    def save(self, complaint):


        query = """

        INSERT INTO Complaint
        (
            Property_ID,
            Owner_ID,
            Tenant_ID,
            Complaint_By,
            Title,
            Description,
            Complaint_Date,
            Status
        )

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

        """



        cursor=self.__conn.cursor()



        values=(

            complaint.get_property_id(),

            complaint.get_owner_id(),

            complaint.get_tenant_id(),

            complaint.get_complaint_by(),

            complaint.get_title(),

            complaint.get_description(),

            complaint.get_complaint_date(),

            complaint.get_status()

        )



        cursor.execute(query,values)


        self.__conn.commit()


        cursor.close()




    # =========================
    # GET ALL COMPLAINT
    # =========================

    def find_all(self):


        query="""

        SELECT

        Complaint_ID,
        Property_ID,
        Complaint_By,
        Title,
        Description,
        Complaint_Date,
        Status

        FROM Complaint

        """



        cursor=self.__conn.cursor()


        cursor.execute(query)



        data=cursor.fetchall()



        cursor.close()



        return data