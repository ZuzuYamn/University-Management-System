from tkinter import ttk

from WindowUI import UIAttributes, UIType


# Joseph: table for the data
class TableView:
    def __init__(self, db, ui_attrs: UIAttributes):  # fnctn to make a new tableview(to manage data in table format)
        self.tv = None
        self.db = db  # save the new data
        self.shows_gpa = ui_attrs == UIType.Students.value  # l nshuf iza mn hot gpa columns (not in prof w director)
        self.is_shown = True

        style = ttk.Style()
        style.configure("mystyle.Treeview", font=("Calibri", 13), rowheight=50)  # nhot font style w row height
        style.configure("mystyle.Treeview.Heading", font=("Calibri", 13))  # heading fonts

    def bind(self, get_data, root):
        # create a treeview with 9 columns
        columns = (1, 2, 3, 4, 5, 6, 7, 8)
        if self.shows_gpa:
            columns += (9,)

        self.tv = ttk.Treeview(root, columns=columns, style="mystyle.Treeview", selectmode="browse")
        self.tv.bind("<ButtonRelease-1>", get_data)  # nekhd data aal click w ynhato bl fields

        self.tv.heading(1, text="ID")  # heading ID l awal columns , width 40 (same for blw only width !=)
        self.tv.column(1, minwidth=60, width=60, stretch=True)
        self.tv.heading(2, text="Name")  # name
        self.tv.column(2, stretch=True)
        self.tv.heading(3, text="Program")  # prog
        self.tv.column(3, minwidth=120, width=120, stretch=True)
        self.tv.heading(4, text="Gender")  # gender
        self.tv.column(4, minwidth=80, width=80, stretch=True)
        self.tv.heading(5, text="Age")  # age
        self.tv.column(5, minwidth=40, width=40, stretch=True)
        self.tv.heading(6, text="Email")  # email
        self.tv.column(6, stretch=True)
        self.tv.heading(7, text="Mobile")  # nmb
        self.tv.column(7, width=80, stretch=True)
        self.tv.heading(8, text="Address")  # address
        self.tv.column(8, width=180, stretch=True)

        if self.shows_gpa:  # if we wanna put gpa, zid column heading GPA w zid width l table
            self.tv.heading(9, text="GPA")
            self.tv.column(9, minwidth=40, width=40, stretch=True)

        self.tv['show'] = 'headings'  # start the display from the heading
        self.show()

    def display_all(self):
        for item in self.tv.get_children():
            self.tv.delete(item)

        for item in self.db.fetch():
            self.tv.insert("", "end", values=item)  # add record aa ekhr l table

    def show(self):
        self.tv.grid(row=0, column=1, rowspan=2, sticky="nsew")
        self.is_shown = True

    def hide(self):
        self.tv.grid_forget()
        self.is_shown = False
