class Complaint:

    def __init__(self,
        complaint_id=None,
        tenant_id=None,
        complaint_title="",
        complaint_description="",
        complaint_date=None,
        complaint_status="Pending"):

        self.__complaint_id = complaint_id
        self.__tenant_id = tenant_id
        self.__complaint_title = complaint_title
        self.__complaint_description = complaint_description
        self.__complaint_date = complaint_date
        self.__complaint_status = complaint_status

    # ==========================
    # Getter Methods
    # ==========================

    def get_complaint_id(self):
        return self.__complaint_id

    def get_tenant_id(self):
        return self.__tenant_id

    def get_complaint_title(self):
        return self.__complaint_title

    def get_complaint_description(self):
        return self.__complaint_description

    def get_complaint_date(self):
        return self.__complaint_date

    def get_complaint_status(self):
        return self.__complaint_status

    # ==========================
    # Setter Methods
    # ==========================

    def set_complaint_id(self, complaint_id):
        self.__complaint_id = complaint_id

    def set_tenant_id(self, tenant_id):
        self.__tenant_id = tenant_id

    def set_complaint_title(self, complaint_title):
        self.__complaint_title = complaint_title

    def set_complaint_description(self, complaint_description):
        self.__complaint_description = complaint_description

    def set_complaint_date(self, complaint_date):
        self.__complaint_date = complaint_date

    def set_complaint_status(self, complaint_status):
        self.__complaint_status = complaint_status
