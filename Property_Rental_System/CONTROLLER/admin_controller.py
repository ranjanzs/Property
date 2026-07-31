from MODEL.admin import Admin
from DAO.admin_dao import AdminDAO



class AdminController:



    def __init__(self):

        self.__admin_dao = AdminDAO()



    # =========================
    # ADD ADMIN
    # =========================

    def add_admin(self,
                  username,
                  password,
                  full_name,
                  email,
                  phone):


        admin = Admin(

            username,

            password,

            full_name,

            email,

            phone

        )


        self.__admin_dao.save(admin)



    # =========================
    # ADMIN LOGIN
    # =========================

    def login_admin(self, username, password):


        admin = self.__admin_dao.login(

            username,

            password

        )


        if admin:


            return True


        else:


            return False