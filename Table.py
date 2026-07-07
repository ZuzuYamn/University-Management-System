from tkinter import ttk

from WindowUI import UIAttributes, UIType



class TableView:
    def __init__(self, db, ui_attrs: UIAttributes):  
        self.tv = None
        self.db = db  
        self.shows_gpa = ui_attrs == UIType.Students.value  
        self.is_shown = True

        style = ttk.Style()
        style.configure("mystyle.Treeview", font=("Calibri", 13), rowheight=50)  
        style.configure("mystyle.Treeview.Heading", font=("Calibri", 13))  

    def bind(self, get_data, root):
       
        columns = (1, 2, 3, 4, 5, 6, 7, 8)
        if self.shows_gpa:
            columns += (9,)

        self.tv = ttk.Treeview(root, columns=columns, style="mystyle.Treeview", selectmode="browse")
        self.tv.bind("<ButtonRelease-1>", get_data)  

        self.tv.heading(1, text="ID")  
        self.tv.column(1, minwidth=60, width=60, stretch=True)
        self.tv.heading(2, text="Name")  
        self.tv.column(2, stretch=True)
        self.tv.heading(3, text="Program") 
        self.tv.column(3, minwidth=120, width=120, stretch=True)
        self.tv.heading(4, text="Gender") 
        self.tv.column(4, minwidth=80, width=80, stretch=True)
        self.tv.heading(5, text="Age")  
        self.tv.column(5, minwidth=40, width=40, stretch=True)
        self.tv.heading(6, text="Email")  
        self.tv.column(6, stretch=True)
        self.tv.heading(7, text="Mobile") 
        self.tv.column(7, width=80, stretch=True)
        self.tv.heading(8, text="Address")  
        self.tv.column(8, width=180, stretch=True)

        if self.shows_gpa:  
            self.tv.heading(9, text="GPA")
            self.tv.column(9, minwidth=40, width=40, stretch=True)

        self.tv['show'] = 'headings'  
        self.show()

    def display_all(self):
        for item in self.tv.get_children():
            self.tv.delete(item)

        for item in self.db.fetch():
            self.tv.insert("", "end", values=item)

    def show(self):
        self.tv.grid(row=0, column=1, rowspan=2, sticky="nsew")
        self.is_shown = True

    def hide(self):
        self.tv.grid_forget()
        self.is_shown = False
