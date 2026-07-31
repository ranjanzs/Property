class Rent:

    def __init__(self, tenant_id, rent_month, rent_year,
                 amount, due_date, payment_date=None,
                 payment_status="Pending"):


        self.__tenant_id = tenant_id
        self.__rent_month = rent_month
        self.__rent_year = rent_year
        self.__amount = amount
        self.__due_date = due_date
        self.__payment_date = payment_date
        self.__payment_status = payment_status



    # ---------- Getter Methods ----------

    def get_tenant_id(self):
        return self.__tenant_id


    def get_rent_month(self):
        return self.__rent_month


    def get_rent_year(self):
        return self.__rent_year


    def get_amount(self):
        return self.__amount


    def get_due_date(self):
        return self.__due_date


    def get_payment_date(self):
        return self.__payment_date


    def get_payment_status(self):
        return self.__payment_status



    # ---------- Setter Methods ----------

    def set_tenant_id(self, tenant_id):
        self.__tenant_id = tenant_id


    def set_rent_month(self, rent_month):
        self.__rent_month = rent_month


    def set_rent_year(self, rent_year):
        self.__rent_year = rent_year


    def set_amount(self, amount):
        self.__amount = amount


    def set_due_date(self, due_date):
        self.__due_date = due_date


    def set_payment_date(self, payment_date):
        self.__payment_date = payment_date


    def set_payment_status(self, payment_status):
        self.__payment_status = payment_status