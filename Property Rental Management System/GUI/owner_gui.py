import tkinter as tk
from tkinter import ttk, messagebox

from DAO.owner_dao import OwnerDAO
from MODEL.owner import Owner


class OwnerGUI:

    def __init__(self, root):

        self.root = root

        self.dao = OwnerDAO()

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
            text="OWNER MANAGEMENT",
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

            "Owner Name",
            "Gender",
            "Phone",
            "Email",
            "Address"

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
            command=self.add_owner
        ).grid(
            row=0,
            column=0,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Update",
            width=15,
            command=self.update_owner
        ).grid(
            row=0,
            column=1,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Delete",
            width=15,
            command=self.delete_owner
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
            "Name",
            "Gender",
            "Phone",
            "Email",
            "Address"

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
                width=140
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


        records = self.dao.get_all_owners()


        for row in records:

            self.table.insert(
                "",
                tk.END,
                values=row
            )



    def add_owner(self):

        owner = Owner(

            owner_name=self.entries["Owner Name"].get(),

            gender=self.entries["Gender"].get(),

            phone=self.entries["Phone"].get(),

            email=self.entries["Email"].get(),

            address=self.entries["Address"].get()

        )


        result = self.dao.add_owner(
            owner
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Owner Added"
            )

            self.load_data()



    def update_owner(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        owner = Owner(

            owner_id=data[0],

            owner_name=self.entries["Owner Name"].get(),

            gender=self.entries["Gender"].get(),

            phone=self.entries["Phone"].get(),

            email=self.entries["Email"].get(),

            address=self.entries["Address"].get()

        )


        self.dao.update_owner(
            owner
        )


        self.load_data()



    def delete_owner(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        self.dao.delete_owner(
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

            "Owner Name",
            "Gender",
            "Phone",
            "Email",
            "Address"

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