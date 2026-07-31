from DATABASE.connection import Connection
from MODEL.rent import Rent


class RentDAO:

    def __init__(self):

        db = Connection()

        self.__connection = db.get_connection()
        self.__cursor = self.__connection.cursor()

    # ==========================================
    # Add Rent
    # ==========================================

    def add_rent(self, rent):

        query = """
        INSERT INTO rent
        (
            tenant_id,
            amount,
            rent_month,
            payment_date,
            payment_status
        )
        VALUES
        (
            %s,%s,%s,%s,%s
        )
        """

        values = (
            rent.get_tenant_id(),
            rent.get_amount(),
            rent.get_rent_month(),
            rent.get_payment_date(),
            rent.get_payment_status()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View All Rent Records
    # ==========================================

    def get_all_rents(self):

        query = """
        SELECT
            rent_id,
            tenant_id,
            amount,
            rent_month,
            payment_date,
            payment_status
        FROM rent
        ORDER BY rent_id
        """

        self.__cursor.execute(query)

        return self.__cursor.fetchall()

    # ==========================================
    # Search Rent
    # ==========================================

    def get_rent_by_id(self, rent_id):

        query = """
        SELECT
            rent_id,
            tenant_id,
            amount,
            rent_month,
            payment_date,
            payment_status
        FROM rent
        WHERE rent_id=%s
        """

        self.__cursor.execute(query, (rent_id,))

        return self.__cursor.fetchone()

    # ==========================================
    # Update Rent
    # ==========================================

    def update_rent(self, rent):

        query = """
        UPDATE rent
        SET
            tenant_id=%s,
            amount=%s,
            rent_month=%s,
            payment_date=%s,
            payment_status=%s
        WHERE rent_id=%s
        """

        values = (
            rent.get_tenant_id(),
            rent.get_amount(),
            rent.get_rent_month(),
            rent.get_payment_date(),
            rent.get_payment_status(),
            rent.get_rent_id()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # Delete Rent
    # ==========================================

    def delete_rent(self, rent_id):

        query = """
        DELETE FROM rent
        WHERE rent_id=%s
        """

        self.__cursor.execute(query, (rent_id,))
        self.__connection.commit()

        return self.__cursor.rowcount