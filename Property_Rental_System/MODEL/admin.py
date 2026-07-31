class Admin:

    def __init__(self, username, password, full_name, email, phone, role="Admin"):

        self.__username = username
        self.__password = password
        self.__full_name = full_name
        self.__email = email
        self.__phone = phone
        self.__role = role


    # --------------------------------------------------------------------
    # Getter Methods

    def get_username(self):
        return self.__username


    def get_password(self):
        return self.__password


    def get_full_name(self):
        return self.__full_name


    def get_email(self):
        return self.__email


    def get_phone(self):
        return self.__phone


    def get_role(self):
        return self.__role



    # -----------------------------------------------------------------------
    # Setter Methods
    
    def set_username(self, username):
        self.__username = username


    def set_password(self, password):
        self.__password = password


    def set_full_name(self, full_name):
        self.__full_name = full_name


    def set_email(self, email):
        self.__email = email


    def set_phone(self, phone):
        self.__phone = phone


    def set_role(self, role):
        self.__role = role