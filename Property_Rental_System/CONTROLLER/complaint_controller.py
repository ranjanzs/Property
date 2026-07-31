from MODEL.complaint import Complaint
from DAO.complaint_dao import ComplaintDAO



class ComplaintController:


    def __init__(self):

        self.__complaint_dao=ComplaintDAO()




    # =========================
    # ADD COMPLAINT
    # =========================

    def add_complaint(

        self,
        property_id,
        complaint_by,
        title,
        description,
        complaint_date,
        owner_id=None,
        tenant_id=None,
        status="Pending"

    ):


        complaint=Complaint(

            property_id,

            complaint_by,

            title,

            description,

            complaint_date,

            owner_id,

            tenant_id,

            status

        )



        self.__complaint_dao.save(complaint)




    # =========================
    # GET ALL
    # =========================

    def get_all_complaints(self):


        return self.__complaint_dao.find_all()