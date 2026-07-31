class Complaint:

    def __init__(self, property_id, complaint_by, title,
                 description, complaint_date,
                 owner_id=None, tenant_id=None,
                 status="Pending"):


        self.__property_id = property_id
        self.__owner_id = owner_id
        self.__tenant_id = tenant_id
        self.__complaint_by = complaint_by
        self.__title = title
        self.__description = description
        self.__complaint_date = complaint_date
        self.__status = status



    # --------------------------------------------------------------------
    # Getter Methods

    def get_property_id(self):
        return self.__property_id


    def get_owner_id(self):
        return self.__owner_id


    def get_tenant_id(self):
        return self.__tenant_id


    def get_complaint_by(self):
        return self.__complaint_by


    def get_title(self):
        return self.__title


    def get_description(self):
        return self.__description


    def get_complaint_date(self):
        return self.__complaint_date


    def get_status(self):
        return self.__status


    # -----------------------------------------------------------------------
    # Setter Methods

    def set_property_id(self, property_id):
        self.__property_id = property_id


    def set_owner_id(self, owner_id):
        self.__owner_id = owner_id


    def set_tenant_id(self, tenant_id):
        self.__tenant_id = tenant_id


    def set_complaint_by(self, complaint_by):
        self.__complaint_by = complaint_by


    def set_title(self, title):
        self.__title = title


    def set_description(self, description):
        self.__description = description


    def set_complaint_date(self, complaint_date):
        self.__complaint_date = complaint_date


    def set_status(self, status):
        self.__status = status