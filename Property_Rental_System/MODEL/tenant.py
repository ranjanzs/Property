class Tenant:

    def __init__(self, property_id, tenant_name, phone, email,
                 aadhar_no, occupation, move_in_date,
                 move_out_date=None, status="Active"):


        self.__property_id = property_id
        self.__tenant_name = tenant_name
        self.__phone = phone
        self.__email = email
        self.__aadhar_no = aadhar_no
        self.__occupation = occupation
        self.__move_in_date = move_in_date
        self.__move_out_date = move_out_date
        self.__status = status



    # --------------------------------------------------------------------
    # Getter Methods

    def get_property_id(self):
        return self.__property_id


    def get_tenant_name(self):
        return self.__tenant_name


    def get_phone(self):
        return self.__phone


    def get_email(self):
        return self.__email


    def get_aadhar_no(self):
        return self.__aadhar_no


    def get_occupation(self):
        return self.__occupation


    def get_move_in_date(self):
        return self.__move_in_date


    def get_move_out_date(self):
        return self.__move_out_date


    def get_status(self):
        return self.__status


    # -----------------------------------------------------------------------
    # Setter Methods

    def set_property_id(self, property_id):
        self.__property_id = property_id


    def set_tenant_name(self, tenant_name):
        self.__tenant_name = tenant_name


    def set_phone(self, phone):
        self.__phone = phone


    def set_email(self, email):
        self.__email = email


    def set_aadhar_no(self, aadhar_no):
        self.__aadhar_no = aadhar_no


    def set_occupation(self, occupation):
        self.__occupation = occupation


    def set_move_in_date(self, move_in_date):
        self.__move_in_date = move_in_date


    def set_move_out_date(self, move_out_date):
        self.__move_out_date = move_out_date


    def set_status(self, status):
        self.__status = status