from MODEL.tenant import Tenant
from DAO.tenant_dao import TenantDAO



class TenantController:


    def __init__(self):

        self.__tenant_dao=TenantDAO()




    # =========================
    # ADD TENANT
    # =========================

    def add_tenant(

        self,
        property_id,
        tenant_name,
        phone,
        email,
        aadhar_no,
        occupation,
        move_in_date,
        move_out_date=None,
        status="Active"

    ):


        tenant=Tenant(

            property_id,
            tenant_name,
            phone,
            email,
            aadhar_no,
            occupation,
            move_in_date,
            move_out_date,
            status

        )


        self.__tenant_dao.save(tenant)




    # =========================
    # GET ALL TENANT
    # =========================

    def get_all_tenants(self):


        return self.__tenant_dao.find_all()