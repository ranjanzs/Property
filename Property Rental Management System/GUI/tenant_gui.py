import tkinter as tk
from tkinter import ttk, messagebox

from DAO.tenant_dao import TenantDAO
from MODEL.tenant import Tenant


class TenantGUI:

    def __init__(self, root):

        self.root = root

        self.dao = TenantDAO()

        self.frame = tk.Frame(
            self.root
        )

        self.frame.pack(
            expand=True,
            fill="both"
        )

        self.create_widgets()

        self.load_data()


    def create_widgets(self):

        title = tk.Label(
            self.frame,
            text="TENANT MANAGEMENT",
            font=("Arial", 22, "bold")
        )

        title.pack(
            pady=20
        )


        form = tk.Frame(
            self.frame
        )

        form.pack()


        fields = [

            "Property ID",
            "Tenant Name",
            "Gender",
            "Phone",
            "Email",
            "Address",
            "Username",
            "Password"

        ]


        self.entries = {}


        for i, field in enumerate(fields):

            tk.Label(
                form,
                text=field
            ).grid(
                row=i,
                column=0,
                padx=10,
                pady=5
            )


            entry = tk.Entry(
                form,
                width=30
            )

            entry.grid(
                row=i,
                column=1
            )


            self.entries[field] = entry



        button_frame = tk.Frame(
            self.frame
        )

        button_frame.pack(
            pady=15
        )


        tk.Button(
            button_frame,
            text="Add",
            width=15,
            command=self.add_tenant
        ).grid(
            row=0,
            column=0,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Update",
            width=15,
            command=self.update_tenant
        ).grid(
            row=0,
            column=1,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Delete",
            width=15,
            command=self.delete_tenant
        ).grid(
            row=0,
            column=2,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Back",
            width=15,
            command=self.back
        ).grid(
            row=0,
            column=3,
            padx=5
        )



        columns = (

            "ID",
            "Property ID",
            "Name",
            "Gender",
            "Phone",
            "Email",
            "Address",
            "Username",
            "Password"

        )


        self.table = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings"
        )


        for col in columns:

            self.table.heading(
                col,
                text=col
            )

            self.table.column(
                col,
                width=120
            )


        self.table.pack(
            expand=True,
            fill="both",
            padx=20,
            pady=20
        )


        self.table.bind(
            "<ButtonRelease-1>",
            self.select_record
        )



    def load_data(self):

        for row in self.table.get_children():

            self.table.delete(row)


        records = self.dao.get_all_tenants()


        for row in records:

            self.table.insert(
                "",
                tk.END,
                values=row
            )



    def add_tenant(self):

        tenant = Tenant(

            property_id=self.entries["Property ID"].get(),

            tenant_name=self.entries["Tenant Name"].get(),

            gender=self.entries["Gender"].get(),

            phone=self.entries["Phone"].get(),

            email=self.entries["Email"].get(),

            address=self.entries["Address"].get(),

            username=self.entries["Username"].get(),

            password=self.entries["Password"].get()

        )


        result = self.dao.add_tenant(
            tenant
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Tenant Added"
            )

            self.load_data()



    def update_tenant(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        tenant = Tenant(

            tenant_id=data[0],

            property_id=self.entries["Property ID"].get(),

            tenant_name=self.entries["Tenant Name"].get(),

            gender=self.entries["Gender"].get(),

            phone=self.entries["Phone"].get(),

            email=self.entries["Email"].get(),

            address=self.entries["Address"].get(),

            username=self.entries["Username"].get(),

            password=self.entries["Password"].get()

        )


        self.dao.update_tenant(
            tenant
        )


        self.load_data()



    def delete_tenant(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        self.dao.delete_tenant(
            data[0]
        )


        self.load_data()



    def select_record(self,event):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        fields = [

            "Property ID",
            "Tenant Name",
            "Gender",
            "Phone",
            "Email",
            "Address",
            "Username",
            "Password"

        ]


        for index,field in enumerate(fields):

            self.entries[field].delete(
                0,
                tk.END
            )

            self.entries[field].insert(
                0,
                data[index+1]
            )



    def back(self):

        from GUI.admin_dashboard import AdminDashboard


        self.frame.destroy()


        AdminDashboard(
            self.root
        )