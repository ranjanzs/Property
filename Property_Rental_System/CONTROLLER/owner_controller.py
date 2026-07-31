from MODEL.owner import Owner
from DAO.owner_dao import OwnerDAO



class OwnerController:


    def __init__(self):

        self.__owner_dao = OwnerDAO()



    # =========================
    # ADD OWNER
    # =========================

    def add_owner(
            self,
            owner_name,
            phone,
            email,
            address,
            aadhar_no):


        owner = Owner(

            owner_name,

            phone,

            email,

            address,

            aadhar_no

        )


        self.__owner_dao.save(owner)




    # =========================
    # GET ALL OWNER
    # =========================

    def get_all_owner(self):


        return self.__owner_dao.find_all()