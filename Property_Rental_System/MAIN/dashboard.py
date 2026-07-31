from CONTROLLER.admin_controller import AdminController
from DASHBOARD.admin_dashboard import AdminDashboard



class Dashboard:


    def __init__(self):

        self.admin_controller = AdminController()

        self.admin_dashboard = AdminDashboard()



    # ==========================
    # MAIN MENU
    # ==========================

    def show(self):


        while True:


            print("\n======================================")

            print("   PROPERTY RENTAL MANAGEMENT SYSTEM")

            print("======================================")


            print("\n1. Admin")

            print("2. Property Owner")

            print("3. Tenant")

            print("4. Exit")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                self.admin_login()



            elif choice == 2:


                print("\nOwner Module Coming Soon")



            elif choice == 3:


                print("\nTenant Module Coming Soon")



            elif choice == 4:


                print("\nThank You")

                break



            else:


                print("\nInvalid Choice")




    # ==========================
    # ADMIN LOGIN
    # ==========================

    def admin_login(self):


        print("\n========== ADMIN LOGIN ==========")


        username = input("Username : ")

        password = input("Password : ")



        admin = self.admin_controller.login(

            username,

            password

        )



        if admin:


            print("\nLogin Successful")

            print("Welcome", admin.get_full_name())


            self.admin_dashboard.show()



        else:


            print("\nInvalid Username or Password")