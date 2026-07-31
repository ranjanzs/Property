class Property:

    def __init__(
        self,
        property_id=None,
        owner_id=None,
        property_name="",
        property_type="",
        address="",
        city="",
        rent_amount=0.0,
        status="Available"
    ):

        self.__property_id = property_id
        self.__owner_id = owner_id
        self.__property_name = property_name
        self.__property_type = property_type
        self.__address = address
        self.__city = city
        self.__rent_amount = rent_amount
        self.__status = status

    # ==========================
    # Getter Methods
    # ==========================

    def get_property_id(self):
        return self.__property_id

    def get_owner_id(self):
        return self.__owner_id

    def get_property_name(self):
        return self.__property_name

    def get_property_type(self):
        return self.__property_type

    def get_address(self):
        return self.__address

    def get_city(self):
        return self.__city

    def get_rent_amount(self):
        return self.__rent_amount

    def get_status(self):
        return self.__status

    # ==========================
    # Setter Methods
    # ==========================

    def set_property_id(self, property_id):
        self.__property_id = property_id

    def set_owner_id(self, owner_id):
        self.__owner_id = owner_id

    def set_property_name(self, property_name):
        self.__property_name = property_name

    def set_property_type(self, property_type):
        self.__property_type = property_type

    def set_address(self, address):
        self.__address = address

    def set_city(self, city):
        self.__city = city

    def set_rent_amount(self, rent_amount):
        self.__rent_amount = rent_amount

    def set_status(self, status):
        self.__status = status