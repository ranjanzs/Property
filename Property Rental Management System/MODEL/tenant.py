class Tenant:

    def __init__(
        self,
        tenant_id=None,
        property_id=None,
        tenant_name="",
        gender="",
        phone="",
        email="",
        address="",
        username="",
        password=""
    ):

        self.__tenant_id = tenant_id
        self.__property_id = property_id
        self.__tenant_name = tenant_name
        self.__gender = gender
        self.__phone = phone
        self.__email = email
        self.__address = address
        self.__username = username
        self.__password = password

    # ==========================
    # Getter Methods
    # ==========================

    def get_tenant_id(self):
        return self.__tenant_id

    def get_property_id(self):
        return self.__property_id

    def get_tenant_name(self):
        return self.__tenant_name

    def get_gender(self):
        return self.__gender

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email

    def get_address(self):
        return self.__address

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    # ==========================
    # Setter Methods
    # ==========================

    def set_tenant_id(self, tenant_id):
        self.__tenant_id = tenant_id

    def set_property_id(self, property_id):
        self.__property_id = property_id

    def set_tenant_name(self, tenant_name):
        self.__tenant_name = tenant_name

    def set_gender(self, gender):
        self.__gender = gender

    def set_phone(self, phone):
        self.__phone = phone

    def set_email(self, email):
        self.__email = email

    def set_address(self, address):
        self.__address = address

    def set_username(self, username):
        self.__username = username

    def set_password(self, password):
        self.__password = password