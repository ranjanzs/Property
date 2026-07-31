import tkinter as tk
from tkinter import ttk,messagebox

from CONTROLLER.complaint_controller import ComplaintController




class ComplaintGUI:


    def __init__(self):


        self.window=tk.Toplevel()


        self.window.title(
            "Complaint Management"
        )


        self.window.geometry(
            "950x650"
        )


        self.window.configure(
            bg="white"
        )


        self.controller=ComplaintController()


        self.create_ui()




    # =========================
    # UI
    # =========================

    def create_ui(self):


        tk.Label(

            self.window,

            text="COMPLAINT MANAGEMENT",

            bg="black",

            fg="white",

            font=("Arial",22,"bold")

        ).pack(

            fill="x"

        )



        frame=tk.Frame(

            self.window,

            bg="white"

        )

        frame.pack(pady=15)




        self.entries={}



        fields=[

            "Property ID",

            "Complaint By",

            "Title",

            "Description",

            "Complaint Date",

            "Owner ID",

            "Tenant ID"

        ]




        for i,f in enumerate(fields):


            tk.Label(

                frame,

                text=f,

                bg="white",

                width=18,

                anchor="w"

            ).grid(

                row=i,

                column=0,

                pady=5

            )




            entry=tk.Entry(

                frame,

                width=35

            )



            entry.grid(

                row=i,

                column=1

            )



            self.entries[f]=entry





        tk.Button(

            self.window,

            text="ADD COMPLAINT",

            width=20,

            command=self.add_complaint

        ).pack(

            pady=10

        )





        self.table=ttk.Treeview(

            self.window,

            columns=(

                "ID",

                "Property",

                "By",

                "Title",

                "Description",

                "Date",

                "Status"

            ),

            show="headings"

        )





        for col in self.table["columns"]:


            self.table.heading(

                col,

                text=col

            )




        self.table.pack(

            fill="both",

            expand=True,

            padx=20

        )



        self.load_data()





    # =========================
    # ADD COMPLAINT
    # =========================

    def add_complaint(self):


        try:


            owner_id=self.entries["Owner ID"].get()

            tenant_id=self.entries["Tenant ID"].get()



            if owner_id=="":

                owner_id=None

            else:

                owner_id=int(owner_id)



            if tenant_id=="":

                tenant_id=None

            else:

                tenant_id=int(tenant_id)




            self.controller.add_complaint(


                int(

                    self.entries["Property ID"].get()

                ),


                self.entries["Complaint By"].get(),


                self.entries["Title"].get(),


                self.entries["Description"].get(),


                self.entries["Complaint Date"].get(),


                owner_id,


                tenant_id

            )



            messagebox.showinfo(

                "Success",

                "Complaint Added Successfully"

            )



            self.load_data()



        except Exception as e:


            messagebox.showerror(

                "Error",

                str(e)

            )





    # =========================
    # LOAD DATA
    # =========================

    def load_data(self):


        for row in self.table.get_children():

            self.table.delete(row)



        data=self.controller.get_all_complaints()



        for item in data:


            self.table.insert(

                "",

                "end",

                values=item

            )