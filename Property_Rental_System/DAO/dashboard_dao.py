from SQL.connection import Connection


class DashboardDAO:


    def __init__(self):

        db = Connection()

        self.__conn = db.get_connection()



    # ==========================
    # TOTAL PROPERTIES
    # ==========================

    def total_properties(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Property"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]



    # ==========================
    # TOTAL OWNERS
    # ==========================

    def total_owners(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Owner"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]



    # ==========================
    # TOTAL TENANTS
    # ==========================

    def total_tenants(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Tenant"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]



    # ==========================
    # OCCUPIED PROPERTY
    # ==========================

    def occupied_properties(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Property WHERE Status='Occupied'"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]



    # ==========================
    # VACANT PROPERTY
    # ==========================

    def vacant_properties(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Property WHERE Status='Vacant'"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]



    # ==========================
    # TOTAL COMPLAINTS
    # ==========================

    def total_complaints(self):

        cursor = self.__conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM Complaint"
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0]