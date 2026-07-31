import tkinter as tk
from tkinter import ttk, messagebox

from DAO.complaint_dao import ComplaintDAO
from MODEL.complaint import Complaint


class ComplaintGUI:

    def __init__(self, root):

        self.root = root

        self.dao = ComplaintDAO()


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
            text="COMPLAINT MANAGEMENT",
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

            "Tenant ID",
            "Complaint Title",
            "Description",
            "Complaint Date",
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
                width=35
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
            command=self.add_complaint
        ).grid(
            row=0,
            column=0,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Update",
            width=15,
            command=self.update_complaint
        ).grid(
            row=0,
            column=1,
            padx=5
        )


        tk.Button(
            button_frame,
            text="Delete",
            width=15,
            command=self.delete_complaint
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
            "Tenant ID",
            "Title",
            "Description",
            "Date",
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
                width=150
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


        records = self.dao.get_all_complaints()


        for row in records:

            self.table.insert(
                "",
                tk.END,
                values=row
            )



    def add_complaint(self):

        complaint = Complaint(

            tenant_id=self.entries["Tenant ID"].get(),

            complaint_title=self.entries["Complaint Title"].get(),

            complaint_description=self.entries["Description"].get(),

            complaint_date=self.entries["Complaint Date"].get(),

            complaint_status=self.entries["Status"].get()

        )


        result = self.dao.add_complaint(
            complaint
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Complaint Added"
            )

            self.load_data()



    def update_complaint(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]



        complaint = Complaint(

            complaint_id=data[0],

            tenant_id=self.entries["Tenant ID"].get(),

            complaint_title=self.entries["Complaint Title"].get(),

            complaint_description=self.entries["Description"].get(),

            complaint_date=self.entries["Complaint Date"].get(),

            complaint_status=self.entries["Status"].get()

        )


        self.dao.update_complaint(
            complaint
        )


        self.load_data()



    def delete_complaint(self):

        selected = self.table.focus()


        if selected == "":

            return


        data = self.table.item(
            selected
        )["values"]


        self.dao.delete_complaint(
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

            "Tenant ID",
            "Complaint Title",
            "Description",
            "Complaint Date",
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