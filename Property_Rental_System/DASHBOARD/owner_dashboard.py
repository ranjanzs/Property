class OwnerDashboard:


    def __init__(self):

        pass



    # ==============================
    # OWNER DASHBOARD
    # ==============================

    def show(self):

        while True:


            print("\n================================")
            print("          OWNER DASHBOARD")
            print("================================")


            print("1. My Properties")

            print("2. Occupied Properties")

            print("3. Vacant Properties")

            print("4. Tenant Details")

            print("5. Pending Rent")

            print("6. Complaint Management")

            print("7. Update Password")

            print("8. Logout")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:

                self.my_properties()



            elif choice == 2:

                self.occupied_properties()



            elif choice == 3:

                self.vacant_properties()



            elif choice == 4:

                self.tenant_details()



            elif choice == 5:

                self.pending_rent()



            elif choice == 6:

                self.complaint_management()



            elif choice == 7:

                self.update_password()



            elif choice == 8:

                print("\nOwner Logout")

                break



            else:

                print("\nInvalid Choice")







    # ==============================
    # MY PROPERTIES
    # ==============================

    def my_properties(self):


        print("\n========== MY PROPERTIES ==========")


        print("\nProperty Details Loading...")

        print("--------------------------------")

        print("Property Name :")

        print("Property Type :")

        print("Address      :")

        print("Monthly Rent :")

        print("Status       :")

        print("--------------------------------")







    # ==============================
    # OCCUPIED PROPERTY
    # ==============================

    def occupied_properties(self):


        print("\n========== OCCUPIED PROPERTIES ==========")


        print("\nShowing Currently Rented Properties")







    # ==============================
    # VACANT PROPERTY
    # ==============================

    def vacant_properties(self):


        print("\n========== VACANT PROPERTIES ==========")


        print("\nShowing Available Properties")







    # ==============================
    # TENANT DETAILS
    # ==============================

    def tenant_details(self):


        print("\n========== TENANT DETAILS ==========")


        print("\nTenant Information Loading...")

        print("--------------------------------")

        print("Tenant Name :")

        print("Phone       :")

        print("Email       :")

        print("Property    :")

        print("Rent Status :")

        print("--------------------------------")







    # ==============================
    # PENDING RENT
    # ==============================

    def pending_rent(self):


        print("\n========== PENDING RENT ==========")


        print("\nPending Rent Details Loading...")







    # ==============================
    # COMPLAINT MANAGEMENT
    # ==============================

    def complaint_management(self):


        while True:


            print("\n========== COMPLAINT MANAGEMENT ==========")


            print("1. Add Complaint")

            print("2. View Complaint")

            print("3. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                print("\nRegister Complaint")



            elif choice == 2:


                print("\nView Complaint Details")



            elif choice == 3:


                break



            else:


                print("\nInvalid Choice")


    # ==============================
    # UPDATE PASSWORD
    # ==============================

    def update_password(self):


        print("\n========== UPDATE PASSWORD ==========")


        old_password = input("Enter Old Password : ")


        new_password = input("Enter New Password : ")



        print("\nPassword Updated Successfully")