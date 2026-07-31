import tkinter as tk

from GUI.login_gui import LoginGUI


class PropertyRentalSystem:

    def __init__(self): # constructor 

        self.root = tk.Tk() #root means the main (parent) window of your application.

        self.root.title(
            "Property Rental Management System"
        )

        # Expandable Window
        self.root.geometry("1100x700")

        self.root.minsize(900,600)

        self.root.resizable(True,True)


        LoginGUI(self.root)


        self.root.mainloop()



if __name__ == "__main__": app = PropertyRentalSystem() # for program checking