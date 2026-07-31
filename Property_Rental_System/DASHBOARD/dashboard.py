# from DASHBOARD.admin_dashboard import AdminDashboard
# from DASHBOARD.owner_dashboard import OwnerDashboard
# from DASHBOARD.tenant_dashboard import TenantDashboard


# class Dashboard:


#     def __init__(self):

#         self.admin_dashboard = AdminDashboard()

#         self.owner_dashboard = OwnerDashboard()

#         self.tenant_dashboard = TenantDashboard()



#     def show(self):

#         while True:


#             print("\n======================================")

#             print(" PROPERTY RENTAL MANAGEMENT SYSTEM ")

#             print("======================================")


#             print("1. Admin")

#             print("2. Property Owner")

#             print("3. Tenant")

#             print("4. Exit")



#             choice = int(input("\nEnter Choice : "))



#             if choice == 1:

#                 self.admin_dashboard.show()



#             elif choice == 2:

#                 self.owner_dashboard.show()



#             elif choice == 3:

#                 self.tenant_dashboard.show()



#             elif choice == 4:

#                 print("\nThank You")

#                 break



#             else:

#                 print("\nInvalid Choice")