class Owner:

    def __init__(
        self,
        owner_id=None,
        owner_name="",
        gender="",
        phone="",
        email="",
        address=""
    ):

        self.__owner_id = owner_id
        self.__owner_name = owner_name
        self.__gender = gender
        self.__phone = phone
        self.__email = email
        self.__address = address

    # ==========================
    # Getter Methods
    # ==========================

    def get_owner_id(self):
        return self.__owner_id

    def get_owner_name(self):
        return self.__owner_name

    def get_gender(self):
        return self.__gender

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email

    def get_address(self):
        return self.__address

    # ==========================
    # Setter Methods
    # ==========================

    def set_owner_id(self, owner_id):
        self.__owner_id = owner_id

    def set_owner_name(self, owner_name):
        self.__owner_name = owner_name

    def set_gender(self, gender):
        self.__gender = gender

    def set_phone(self, phone):
        self.__phone = phone

    def set_email(self, email):
        self.__email = email

    def set_address(self, address):
        self.__address = address