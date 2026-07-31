class Property:

    def __init__(self, owner_id, property_name, property_type,
                 address, city, state, pincode,
                 monthly_rent, status="Vacant"):


        self.__owner_id = owner_id
        self.__property_name = property_name
        self.__property_type = property_type
        self.__address = address
        self.__city = city
        self.__state = state
        self.__pincode = pincode
        self.__monthly_rent = monthly_rent
        self.__status = status



     # --------------------------------------------------------------------
    # Getter Methods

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


    def get_state(self):
        return self.__state


    def get_pincode(self):
        return self.__pincode


    def get_monthly_rent(self):
        return self.__monthly_rent


    def get_status(self):
        return self.__status


    # -----------------------------------------------------------------------
    # Setter Methods
    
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


    def set_state(self, state):
        self.__state = state


    def set_pincode(self, pincode):
        self.__pincode = pincode


    def set_monthly_rent(self, monthly_rent):
        self.__monthly_rent = monthly_rent


    def set_status(self, status):
        self.__status = status