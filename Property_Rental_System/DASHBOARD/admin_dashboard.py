from CONTROLLER.owner_controller import OwnerController
from CONTROLLER.property_controller import PropertyController
from CONTROLLER.tenant_controller import TenantController
from CONTROLLER.rent_controller import RentController
from CONTROLLER.complaint_controller import ComplaintController

from DAO.dashboard_dao import DashboardDAO



class AdminDashboard:


    def __init__(self):

        self.property_controller = PropertyController()

        self.owner_controller = OwnerController()

        self.tenant_controller = TenantController()

        self.rent_controller = RentController()

        self.complaint_controller = ComplaintController()

        self.dashboard_dao = DashboardDAO()



    # ==============================
    # ADMIN DASHBOARD
    # ==============================

    def show(self):


        while True:


            self.dashboard_overview()


            print("\n========== ADMIN MENU ==========")


            print("1. Property Management")

            print("2. Owner Management")

            print("3. Tenant Management")

            print("4. Rent Management")

            print("5. Complaint Management")

            print("6. Logout")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:

                self.property_management()



            elif choice == 2:

                self.owner_management()



            elif choice == 3:

                self.tenant_management()



            elif choice == 4:

                self.rent_management()



            elif choice == 5:

                self.complaint_management()



            elif choice == 6:


                print("\nAdmin Logout")

                break



            else:


                print("\nInvalid Choice")




    # ==============================
    # DASHBOARD OVERVIEW
    # ==============================

    def dashboard_overview(self):


        print("\n======================================")

        print("          ADMIN DASHBOARD")

        print("======================================")


        total_properties = self.dashboard_dao.total_properties()

        total_owners = self.dashboard_dao.total_owners()

        total_tenants = self.dashboard_dao.total_tenants()

        occupied = self.dashboard_dao.occupied_properties()

        vacant = self.dashboard_dao.vacant_properties()

        complaints = self.dashboard_dao.total_complaints()



        print("\nTotal Properties          :", total_properties)

        print("Total Property Owners     :", total_owners)

        print("Total Tenants             :", total_tenants)

        print("Occupied Properties       :", occupied)

        print("Vacant Properties         :", vacant)

        print("Monthly Rent Collected    : 0")

        print("Pending Rent              : 0")

        print("Total Complaints          :", complaints)

            # ==============================
    # PROPERTY MANAGEMENT
    # ==============================

    def property_management(self):


        while True:


            print("\n========== PROPERTY MANAGEMENT ==========")


            print("1. Add Property")

            print("2. View Property")

            print("3. View All Properties")

            print("4. Update Property")

            print("5. Delete Property")

            print("6. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                owner_id = int(input("Owner ID : "))

                name = input("Property Name : ")

                ptype = input("Property Type : ")

                address = input("Address : ")

                city = input("City : ")

                state = input("State : ")

                pincode = input("Pincode : ")

                rent = float(input("Monthly Rent : "))

                status = input("Status (Occupied/Vacant) : ")



                self.property_controller.add_property(

                    owner_id,

                    name,

                    ptype,

                    address,

                    city,

                    state,

                    pincode,

                    rent,

                    status

                )



            elif choice == 2:


                property_id = int(input("Property ID : "))


                self.property_controller.view_property(property_id)



            elif choice == 3:


                self.property_controller.view_all_properties()



            elif choice == 4:


                property_id = int(input("Property ID : "))

                rent = float(input("New Monthly Rent : "))

                status = input("New Status : ")



                self.property_controller.update_property(

                    property_id,

                    rent,

                    status

                )



            elif choice == 5:


                property_id = int(input("Property ID : "))


                self.property_controller.delete_property(property_id)



            elif choice == 6:


                break



            else:


                print("Invalid Choice")





    # ==============================
    # OWNER MANAGEMENT
    # ==============================

    def owner_management(self):


        while True:


            print("\n========== OWNER MANAGEMENT ==========")


            print("1. Add Owner")

            print("2. View Owner")

            print("3. View All Owners")

            print("4. Update Owner")

            print("5. Delete Owner")

            print("6. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                owner_name = input("Owner Name : ")

                phone = input("Phone : ")

                email = input("Email : ")

                address = input("Address : ")

                aadhar = input("Aadhar No : ")



                self.owner_controller.add_owner(

                    owner_name,

                    phone,

                    email,

                    address,

                    aadhar

                )



            elif choice == 2:


                owner_id = int(input("Owner ID : "))


                self.owner_controller.view_owner(owner_id)



            elif choice == 3:


                self.owner_controller.view_all_owners()



            elif choice == 4:


                print("Update Owner Connected Soon")



            elif choice == 5:


                print("Delete Owner Connected Soon")



            elif choice == 6:


                break



            else:


                print("Invalid Choice")

                    # ==============================
    # TENANT MANAGEMENT
    # ==============================

    def tenant_management(self):


        while True:


            print("\n========== TENANT MANAGEMENT ==========")


            print("1. Add Tenant")

            print("2. View Tenant")

            print("3. View All Tenants")

            print("4. Update Tenant")

            print("5. Delete Tenant")

            print("6. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                property_id = int(input("Property ID : "))

                name = input("Tenant Name : ")

                phone = input("Phone : ")

                email = input("Email : ")

                aadhar = input("Aadhar No : ")

                occupation = input("Occupation : ")

                move_in = input("Move In Date (YYYY-MM-DD) : ")

                move_out = input("Move Out Date (YYYY-MM-DD) : ")



                if move_out == "":

                    move_out = None



                self.tenant_controller.add_tenant(

                    property_id,

                    name,

                    phone,

                    email,

                    aadhar,

                    occupation,

                    move_in,

                    move_out

                )



            elif choice == 2:


                tenant_id = int(input("Tenant ID : "))


                self.tenant_controller.view_tenant(tenant_id)



            elif choice == 3:


                self.tenant_controller.view_all_tenants()



            elif choice == 4:


                print("Update Tenant Connected Soon")



            elif choice == 5:


                print("Delete Tenant Connected Soon")



            elif choice == 6:


                break



            else:


                print("Invalid Choice")






    # ==============================
    # RENT MANAGEMENT
    # ==============================

    def rent_management(self):


        while True:


            print("\n========== RENT MANAGEMENT ==========")


            print("1. Add Rent")

            print("2. View Rent")

            print("3. View All Rent")

            print("4. Pending Rent")

            print("5. Update Rent")

            print("6. Delete Rent")

            print("7. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                tenant_id = int(input("Tenant ID : "))

                month = input("Rent Month : ")

                year = int(input("Rent Year : "))

                amount = float(input("Amount : "))

                due_date = input("Due Date (YYYY-MM-DD) : ")

                payment_date = input("Payment Date (YYYY-MM-DD) : ")

                status = input("Payment Status : ")



                if payment_date == "":

                    payment_date = None



                self.rent_controller.add_rent(

                    tenant_id,

                    month,

                    year,

                    amount,

                    due_date,

                    payment_date,

                    status

                )



            elif choice == 2:


                rent_id = int(input("Rent ID : "))


                self.rent_controller.view_rent(rent_id)



            elif choice == 3:


                self.rent_controller.view_all_rents()



            elif choice == 4:


                self.rent_controller.view_pending_rent()



            elif choice == 5:


                print("Update Rent Connected Soon")



            elif choice == 6:


                print("Delete Rent Connected Soon")



            elif choice == 7:


                break



            else:


                print("Invalid Choice")

     # ==============================
    # COMPLAINT MANAGEMENT
    # ==============================

    def complaint_management(self):


        while True:


            print("\n========== COMPLAINT MANAGEMENT ==========")


            print("1. Add Complaint")

            print("2. View Complaint")

            print("3. View All Complaints")

            print("4. Pending Complaints")

            print("5. Update Complaint Status")

            print("6. Delete Complaint")

            print("7. Back")



            choice = int(input("\nEnter Choice : "))



            if choice == 1:


                property_id = int(input("Property ID : "))

                complaint_by = input("Complaint By (Owner/Tenant) : ")

                title = input("Complaint Title : ")

                description = input("Description : ")

                complaint_date = input("Complaint Date (YYYY-MM-DD) : ")



                owner_id = None

                tenant_id = None



                if complaint_by == "Owner":


                    owner_id = int(input("Owner ID : "))



                elif complaint_by == "Tenant":


                    tenant_id = int(input("Tenant ID : "))



                else:


                    print("Invalid Complaint Type")

                    continue




                self.complaint_controller.add_complaint(

                    property_id,

                    complaint_by,

                    title,

                    description,

                    complaint_date,

                    owner_id,

                    tenant_id

                )



            elif choice == 2:


                complaint_id = int(input("Complaint ID : "))


                self.complaint_controller.view_complaint(complaint_id)



            elif choice == 3:


                self.complaint_controller.view_all_complaints()



            elif choice == 4:


                self.complaint_controller.view_pending_complaints()



            elif choice == 5:


                complaint_id = int(input("Complaint ID : "))

                status = input("New Status : ")



                self.complaint_controller.update_complaint_status(

                    complaint_id,

                    status

                )



            elif choice == 6:


                complaint_id = int(input("Complaint ID : "))


                self.complaint_controller.delete_complaint(

                    complaint_id

                )



            elif choice == 7:


                break



            else:


                print("Invalid Choice")