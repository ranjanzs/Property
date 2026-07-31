from DATABASE.connection import Connection
from MODEL.complaint import Complaint


class ComplaintDAO:

    def __init__(self):

        db = Connection()

        self.__connection = db.get_connection()
        self.__cursor = self.__connection.cursor()

    # ==========================================
    # Add Complaint
    # ==========================================

    def add_complaint(self, complaint):

        query = """
        INSERT INTO complaint
        (
            tenant_id,
            complaint_title,
            complaint_description,
            complaint_date,
            complaint_status
        )
        VALUES
        (
            %s,%s,%s,%s,%s
        )
        """

        values = (
            complaint.get_tenant_id(),
            complaint.get_complaint_title(),
            complaint.get_complaint_description(),
            complaint.get_complaint_date(),
            complaint.get_complaint_status()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View All Complaints
    # ==========================================

    def get_all_complaints(self):

        query = """
        SELECT
            complaint_id,
            tenant_id,
            complaint_title,
            complaint_description,
            complaint_date,
            complaint_status
        FROM complaint
        ORDER BY complaint_id
        """

        self.__cursor.execute(query)

        return self.__cursor.fetchall()

    # ==========================================
    # Search Complaint
    # ==========================================

    def get_complaint_by_id(self, complaint_id):

        query = """
        SELECT
            complaint_id,
            tenant_id,
            complaint_title,
            complaint_description,
            complaint_date,
            complaint_status
        FROM complaint
        WHERE complaint_id=%s
        """

        self.__cursor.execute(query, (complaint_id,))

        return self.__cursor.fetchone()

    # ==========================================
    # Update Complaint
    # ==========================================

    def update_complaint(self, complaint):

        query = """
        UPDATE complaint
        SET
            tenant_id=%s,
            complaint_title=%s,
            complaint_description=%s,
            complaint_date=%s,
            complaint_status=%s
        WHERE complaint_id=%s
        """

        values = (
            complaint.get_tenant_id(),
            complaint.get_complaint_title(),
            complaint.get_complaint_description(),
            complaint.get_complaint_date(),
            complaint.get_complaint_status(),
            complaint.get_complaint_id()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # Delete Complaint
    # ==========================================

    def delete_complaint(self, complaint_id):

        query = """
        DELETE FROM complaint
        WHERE complaint_id=%s
        """

        self.__cursor.execute(query, (complaint_id,))
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View Complaints By Tenant
    # ==========================================

    def get_complaints_by_tenant(self, tenant_id):

        query = """
        SELECT
            complaint_id,
            complaint_title,
            complaint_description,
            complaint_date,
            complaint_status
        FROM complaint
        WHERE tenant_id=%s
        ORDER BY complaint_id
        """

        self.__cursor.execute(query, (tenant_id,))

        return self.__cursor.fetchall()