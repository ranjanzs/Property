class TenantDashboard:


    def __init__(self):

        pass

    # ==============================
    # TENANT DASHBOARD
    # ==============================

    def show(self):

        while True:


            print("\n================================")
            print("          TENANT DASHBOARD")
            print("================================")


            print("1. My Property")

            print("2. Rent Details")

            print("3. Complaint Management")

            print("4. Change Password")

            print("5. Logout")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:

                self.my_property()



            elif choice == 2:

                self.rent_details()



            elif choice == 3:

                self.complaint_management()



            elif choice == 4:

                self.change_password()



            elif choice == 5:

                print("\nTenant Logout")

                break



            else:

                print("\nInvalid Choice")







    # ==============================
    # MY PROPERTY
    # ==============================

    def my_property(self):


        print("\n========== MY PROPERTY ==========")


        print("\nProperty Details")

        print("--------------------------------")

        print("Property Name :")

        print("Property Type :")

        print("Address      :")

        print("Owner Name   :")

        print("--------------------------------")







    # ==============================
    # RENT DETAILS
    # ==============================

    def rent_details(self):


        print("\n========== RENT DETAILS ==========")


        print("\nMonthly Rent     :")

        print("Due Date         :")

        print("Payment Status   :")


        print("--------------------------------")







    # ==============================
    # COMPLAINT MANAGEMENT
    # ==============================

    def complaint_management(self):


        while True:


            print("\n========== COMPLAINT MANAGEMENT ==========")


            print("1. Add Complaint")

            print("2. View Complaint Status")

            print("3. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                print("\nRegister Complaint")



            elif choice == 2:


                print("\nChecking Complaint Status")



            elif choice == 3:


                break



            else:


                print("\nInvalid Choice")







    # ==============================
    # CHANGE PASSWORD
    # ==============================

    def change_password(self):


        print("\n========== CHANGE PASSWORD ==========")


        old_password = input("Enter Old Password : ")


        new_password = input("Enter New Password : ")



        print("\nPassword Changed Successfully")