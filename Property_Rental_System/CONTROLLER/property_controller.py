from MODEL.property import Property
from DAO.property_dao import PropertyDAO



class PropertyController:


    def __init__(self):

        self.__property_dao = PropertyDAO()



    # =========================
    # ADD PROPERTY
    # =========================

    def add_property(
            self,
            owner_id,
            property_name,
            property_type,
            address,
            city,
            state,
            pincode,
            monthly_rent,
            status):


        property = Property(

            owner_id,
            property_name,
            property_type,
            address,
            city,
            state,
            pincode,
            monthly_rent,
            status

        )


        self.__property_dao.save(property)




    # =========================
    # GET ALL PROPERTY
    # =========================

    def get_all_properties(self):


        return self.__property_dao.find_all()



    # =========================
    # UPDATE PROPERTY
    # =========================

    def update_property(
            self,
            property_id,
            monthly_rent,
            status):


        self.__property_dao.update(

            property_id,

            monthly_rent,

            status

        )



    # =========================
    # DELETE PROPERTY
    # =========================

    def delete_property(self, property_id):


        self.__property_dao.delete(property_id)