from CONTROLLER.admin_controller import AdminController
from DASHBOARD.admin_dashboard import AdminDashboard




class Login:



    def __init__(self):

        self.admin_controller = AdminController()



    def show_login(self):


        while True:


            print("\n==============================")

            print("        ADMIN LOGIN")

            print("==============================")


            username = input("\nUsername : ")

            password = input("Password : ")



            result = self.admin_controller.login_admin(

                username,

                password

            )



            if result:


                print("\nLogin Successful")


                dashboard = AdminDashboard()


                dashboard.show()


                break



            else:


                print("\nInvalid Username or Password")



                choice = input(
                    "\nTry Again? (Y/N): "
                )


                if choice.upper() == "N":

                    break