from tkinter import *
from typing import Optional

from WindowUI import TableWindow, ManipWindow, UIType
from Table import TableView
from students_db import StudentsDatabase
from professors_db import ProfessorsDatabase
from directors_db import DirectorsDatabase


# ===== root =======
root = Tk()                                 
root.title("Students Management System")    
root.configure(bg="#000000")               

# init dbs
students_db = StudentsDatabase()
directors_db = DirectorsDatabase()
profs_db = ProfessorsDatabase()


def show_students_db():
    students_window_tv = TableWindow(root, UIType.Students.value)

    table_view = TableView(students_db, UIType.Students.value)

    table_view.bind(students_window_tv.get_data, students_window_tv.view_root)
    students_window_tv.bind(table_view, students_db)
    table_view.display_all()
    root.withdraw()



    professors_window_tv = TableWindow(root, UIType.Professors.value)

    table_view = TableView(profs_db, UIType.Professors.value)

    table_view.bind(professors_window_tv.get_data, professors_window_tv.view_root)
    professors_window_tv.bind(table_view, profs_db)
    table_view.display_all()
    root.withdraw()



def show_directors_db():
    directors_window_tv = TableWindow(root, UIType.Directors.value)

    table_view = TableView(directors_db, UIType.Directors.value)

    table_view.bind(directors_window_tv.get_data, directors_window_tv.view_root)
    directors_window_tv.bind(table_view, directors_db)
    table_view.display_all()
    root.withdraw()


current_type = UIType.Directors
window: Optional[ManipWindow] = None


def switch_type():
    global current_type
    global window

    if window is not None:
        window.destroy_window()

    match current_type:
        case UIType.Students:
            window = ManipWindow(root, show_professors_db, switch_type, profs_db, UIType.Professors.value)
            current_type = UIType.Professors
        case UIType.Professors:
            window = ManipWindow(root, show_directors_db, switch_type, directors_db, UIType.Directors.value)
            current_type = UIType.Directors
        case _:
            window = ManipWindow(root, show_students_db, switch_type, students_db, UIType.Students.value)
            current_type = UIType.Students

# display all
switch_type()
root.mainloop()
