from tkinter import *
from typing import Optional

from WindowUI import TableWindow, ManipWindow, UIType
from Table import TableView
from students_db import StudentsDatabase
from professors_db import ProfessorsDatabase
from directors_db import DirectorsDatabase

# Joseph - Initialization of the main application window (title - size - bg color).
# ===== root =======
root = Tk()                                 #Initializing the main window , tk() creates the top-level widget and stored it in the var root.
root.title("Students Management System")    #Set the title that appears in the window's title bar at the top.
root.configure(bg="#000000")                #background color black.

# init dbs
students_db = StudentsDatabase()
directors_db = DirectorsDatabase()
profs_db = ProfessorsDatabase()

# mouhanad - [students] creates the input+table window and shows it
def show_students_db():
    students_window_tv = TableWindow(root, UIType.Students.value)

    table_view = TableView(students_db, UIType.Students.value)

    table_view.bind(students_window_tv.get_data, students_window_tv.view_root)
    students_window_tv.bind(table_view, students_db)
    table_view.display_all()
    root.withdraw()


# mouhanad - [professors] creates the input+table window and shows it
def show_professors_db():
    professors_window_tv = TableWindow(root, UIType.Professors.value)

    table_view = TableView(profs_db, UIType.Professors.value)

    table_view.bind(professors_window_tv.get_data, professors_window_tv.view_root)
    professors_window_tv.bind(table_view, profs_db)
    table_view.display_all()
    root.withdraw()


# mouhanad - [directors] creates the input+table window and shows it
def show_directors_db():
    directors_window_tv = TableWindow(root, UIType.Directors.value)

    table_view = TableView(directors_db, UIType.Directors.value)

    table_view.bind(directors_window_tv.get_data, directors_window_tv.view_root)
    directors_window_tv.bind(table_view, directors_db)
    table_view.display_all()
    root.withdraw()


current_type = UIType.Directors
window: Optional[ManipWindow] = None

# andre - switch visible window between [students, professors, directors]
# just a cyclical step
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
