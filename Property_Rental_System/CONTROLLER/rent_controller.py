from MODEL.rent import Rent
from DAO.rent_dao import RentDAO



class RentController:


    def __init__(self):

        self.__rent_dao=RentDAO()




    # =========================
    # ADD RENT
    # =========================

    def add_rent(

        self,
        tenant_id,
        rent_month,
        rent_year,
        amount,
        due_date,
        payment_date=None,
        payment_status="Pending"

    ):



        rent=Rent(

            tenant_id,

            rent_month,

            rent_year,

            amount,

            due_date,

            payment_date,

            payment_status

        )



        self.__rent_dao.save(rent)




    # =========================
    # GET ALL RENT
    # =========================

    def get_all_rents(self):


        return self.__rent_dao.find_all()