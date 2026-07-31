import tkinter as tk
from tkinter import ttk, messagebox

from DAO.property_dao import PropertyDAO
from MODEL.property import Property


class PropertyGUI:

    def __init__(self, root):

        self.root = root

        self.dao = PropertyDAO()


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
            text="PROPERTY MANAGEMENT",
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

            "Owner ID",
            "Property Name",
            "Property Type",
            "Address",
            "City",
            "Rent Amount",
            "Status"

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
            command=self.add_property
        ).grid(
            row=0,
            column=0,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Update",
            width=15,
            command=self.update_property
        ).grid(
            row=0,
            column=1,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Delete",
            width=15,
            command=self.delete_property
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
            "Owner ID",
            "Name",
            "Type",
            "Address",
            "City",
            "Rent",
            "Status"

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


        records = self.dao.get_all_properties()


        for row in records:

            self.table.insert(
                "",
                tk.END,
                values=row
            )



    def add_property(self):

        property = Property(

            owner_id=self.entries["Owner ID"].get(),

            property_name=self.entries["Property Name"].get(),

            property_type=self.entries["Property Type"].get(),

            address=self.entries["Address"].get(),

            city=self.entries["City"].get(),

            rent_amount=self.entries["Rent Amount"].get(),

            status=self.entries["Status"].get()

        )


        result = self.dao.add_property(
            property
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Property Added"
            )

            self.load_data()



    def update_property(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        property = Property(

            property_id=data[0],

            owner_id=self.entries["Owner ID"].get(),

            property_name=self.entries["Property Name"].get(),

            property_type=self.entries["Property Type"].get(),

            address=self.entries["Address"].get(),

            city=self.entries["City"].get(),

            rent_amount=self.entries["Rent Amount"].get(),

            status=self.entries["Status"].get()

        )


        self.dao.update_property(
            property
        )


        self.load_data()



    def delete_property(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        self.dao.delete_property(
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

            "Owner ID",
            "Property Name",
            "Property Type",
            "Address",
            "City",
            "Rent Amount",
            "Status"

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