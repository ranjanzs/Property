
from DATABASE.connection import Connection
from MODEL.owner import Owner


class OwnerDAO:

    def __init__(self):

        db = Connection()
        self.__connection = db.get_connection()
        self.__cursor = self.__connection.cursor()

    # ==========================================
    # Add Owner
    # ==========================================

    def add_owner(self, owner):

        query = """
        INSERT INTO owner
        (
            owner_name,
            gender,
            phone,
            email,
            address
        )
        VALUES
        (
            %s,%s,%s,%s,%s
        )
        """

        values = (
            owner.get_owner_name(),
            owner.get_gender(),
            owner.get_phone(),
            owner.get_email(),
            owner.get_address()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View All Owners
    # ==========================================

    def get_all_owners(self):

        query = """
        SELECT
            owner_id,
            owner_name,
            gender,
            phone,
            email,
            address
        FROM owner
        ORDER BY owner_id
        """

        self.__cursor.execute(query)

        return self.__cursor.fetchall()

    # ==========================================
    # Search Owner
    # ==========================================

    def get_owner_by_id(self, owner_id):

        query = """
        SELECT
            owner_id,
            owner_name,
            gender,
            phone,
            email,
            address
        FROM owner
        WHERE owner_id=%s
        """

        self.__cursor.execute(query, (owner_id,))

        return self.__cursor.fetchone()

    # ==========================================
    # Update Owner
    # ==========================================

    def update_owner(self, owner):

        query = """
        UPDATE owner
        SET
            owner_name=%s,
            gender=%s,
            phone=%s,
            email=%s,
            address=%s
        WHERE owner_id=%s
        """

        values = (
            owner.get_owner_name(),
            owner.get_gender(),
            owner.get_phone(),
            owner.get_email(),
            owner.get_address(),
            owner.get_owner_id()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # Delete Owner
    # ==========================================

    def delete_owner(self, owner_id):

        query = """
        DELETE FROM owner
        WHERE owner_id=%s
        """

        self.__cursor.execute(query, (owner_id,))
        self.__connection.commit()

        return self.__cursor.rowcount