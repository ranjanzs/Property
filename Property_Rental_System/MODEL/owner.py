class Owner:

    def __init__(self, owner_name, phone, email, address, aadhar_no):

        self.__owner_name = owner_name
        self.__phone = phone
        self.__email = email
        self.__address = address
        self.__aadhar_no = aadhar_no


    # --------------------------------------------------------------------
    # Getter Methods

    def get_owner_name(self):
        return self.__owner_name


    def get_phone(self):
        return self.__phone


    def get_email(self):
        return self.__email


    def get_address(self):
        return self.__address


    def get_aadhar_no(self):
        return self.__aadhar_no


    # -----------------------------------------------------------------------
    # Setter Methods

    def set_owner_name(self, owner_name):
        self.__owner_name = owner_name


    def set_phone(self, phone):
        self.__phone = phone


    def set_email(self, email):
        self.__email = email


    def set_address(self, address):
        self.__address = address


    def set_aadhar_no(self, aadhar_no):
        self.__aadhar_no = aadhar_no