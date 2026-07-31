from DATABASE.connection import Connection
from MODEL.property import Property


class PropertyDAO:

    def __init__(self):

        db = Connection()
        self.__connection = db.get_connection()
        self.__cursor = self.__connection.cursor()

    # ==========================================
    # Add Property
    # ==========================================

    def add_property(self, property):

        query = """
        INSERT INTO property
        (
            owner_id,
            property_name,
            property_type,
            address,
            city,
            rent_amount,
            status
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s
        )
        """

        values = (
            property.get_owner_id(),
            property.get_property_name(),
            property.get_property_type(),
            property.get_address(),
            property.get_city(),
            property.get_rent_amount(),
            property.get_status()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View All Properties
    # ==========================================

    def get_all_properties(self):

        query = """
        SELECT
            property_id,
            owner_id,
            property_name,
            property_type,
            address,
            city,
            rent_amount,
            status
        FROM property
        ORDER BY property_id
        """

        self.__cursor.execute(query)

        return self.__cursor.fetchall()

    # ==========================================
    # Search Property
    # ==========================================

    def get_property_by_id(self, property_id):

        query = """
        SELECT
            property_id,
            owner_id,
            property_name,
            property_type,
            address,
            city,
            rent_amount,
            status
        FROM property
        WHERE property_id=%s
        """

        self.__cursor.execute(query, (property_id,))

        return self.__cursor.fetchone()

    # ==========================================
    # Update Property
    # ==========================================

    def update_property(self, property):

        query = """
        UPDATE property
        SET
            owner_id=%s,
            property_name=%s,
            property_type=%s,
            address=%s,
            city=%s,
            rent_amount=%s,
            status=%s
        WHERE property_id=%s
        """

        values = (
            property.get_owner_id(),
            property.get_property_name(),
            property.get_property_type(),
            property.get_address(),
            property.get_city(),
            property.get_rent_amount(),
            property.get_status(),
            property.get_property_id()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # Delete Property
    # ==========================================

    def delete_property(self, property_id):

        query = """
        DELETE FROM property
        WHERE property_id=%s
        """

        self.__cursor.execute(query, (property_id,))
        self.__connection.commit()

        return self.__cursor.rowcount