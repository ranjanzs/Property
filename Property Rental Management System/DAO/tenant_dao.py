from DATABASE.connection import Connection
from MODEL.tenant import Tenant


class TenantDAO:

    def __init__(self):

        db = Connection()
        self.__connection = db.get_connection()
        self.__cursor = self.__connection.cursor()

    # ==========================================
    # Add Tenant
    # ==========================================

    def add_tenant(self, tenant):

        query = """
        INSERT INTO tenant
        (
            property_id,
            tenant_name,
            gender,
            phone,
            email,
            address,
            username,
            password
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s
        )
        """

        values = (
            tenant.get_property_id(),
            tenant.get_tenant_name(),
            tenant.get_gender(),
            tenant.get_phone(),
            tenant.get_email(),
            tenant.get_address(),
            tenant.get_username(),
            tenant.get_password()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # View All Tenants
    # ==========================================

    def get_all_tenants(self):

        query = """
        SELECT
            tenant_id,
            property_id,
            tenant_name,
            gender,
            phone,
            email,
            address,
            username,
            password
        FROM tenant
        ORDER BY tenant_id
        """

        self.__cursor.execute(query)

        return self.__cursor.fetchall()

    # ==========================================
    # Search Tenant
    # ==========================================

    def get_tenant_by_id(self, tenant_id):

        query = """
        SELECT
            tenant_id,
            property_id,
            tenant_name,
            gender,
            phone,
            email,
            address,
            username,
            password
        FROM tenant
        WHERE tenant_id=%s
        """

        self.__cursor.execute(query, (tenant_id,))

        return self.__cursor.fetchone()

    # ==========================================
    # Tenant Login
    # ==========================================

    def login(self, username, password):

        query = """
        SELECT
            tenant_id,
            tenant_name
        FROM tenant
        WHERE username=%s
        AND password=%s
        """

        self.__cursor.execute(query, (username, password))

        return self.__cursor.fetchone()

    # ==========================================
    # Update Tenant
    # ==========================================

    def update_tenant(self, tenant):

        query = """
        UPDATE tenant
        SET
            property_id=%s,
            tenant_name=%s,
            gender=%s,
            phone=%s,
            email=%s,
            address=%s,
            username=%s,
            password=%s
        WHERE tenant_id=%s
        """

        values = (
            tenant.get_property_id(),
            tenant.get_tenant_name(),
            tenant.get_gender(),
            tenant.get_phone(),
            tenant.get_email(),
            tenant.get_address(),
            tenant.get_username(),
            tenant.get_password(),
            tenant.get_tenant_id()
        )

        self.__cursor.execute(query, values)
        self.__connection.commit()

        return self.__cursor.rowcount

    # ==========================================
    # Delete Tenant
    # ==========================================

    def delete_tenant(self, tenant_id):

        query = """
        DELETE FROM tenant
        WHERE tenant_id=%s
        """

        self.__cursor.execute(query, (tenant_id,))
        self.__connection.commit()

        return self.__cursor.rowcount