from dataclasses import dataclass
from enum import Enum
from tkinter import Toplevel, Label, Entry, END, Text, messagebox, Button, ttk, StringVar, BooleanVar

from StudentBill import display_student_bill

# mouhanad - list of available majors to choose from
available_programs = ["Computer Science", "Biology", "Statistics", "Applied Maths", "Architecture", "Interior Design", "Studio Arts", "Fashion"]

# andre - attributes for window customization
@dataclass
class UIAttributes:
    background: str
    add_bg: str
    update_bg: str
    delete_bg: str
    clear_bg: str
    back_bg: str
    font: str
    window_title: str
    title: str


# andre - define attributes for each window type
class UIType(Enum):
    Students = UIAttributes(
        "#2c3e50",
        "#16a085",
        "#2980b9",
        "#c0392b",
        "#f39c12",
        "blue",
        "Calibri",
        "Student Database Management",
        "Students"
    )
    Professors = UIAttributes(
        "#9e7d5c",
        "#16a085",
        "#2980b9",
        "#c0392b",
        "#f39c12",
        "#a67b5b",
        "Calibri",
        "Professors Database Management",
        "Professors"
    )
    Directors = UIAttributes(
        "#ba5d48",
        "#16a085",
        "#2980b9",
        "#c0392b",
        "#f39c12",
        "#c41e3a",
        "Calibri",
        "Directors Database Management",
        "Directors"
    )


# mouhanad - check if this value is a float
# used to make sure the GPA is entered as a float
def check_float(value):
    try:
        float(value)
        return True
    except ValueError: # we don't care about the error itself, just that [value] isn't a float
        return False


# mouhanad - a class to construct and display the table window
# it shows all the items in a given database and provides controls to manage them
class TableWindow:
    def __init__(self, root, ui_attrs: UIAttributes):
        # basic props init
        self.row = None
        self.root = root
        self.treeview = None
        self.db = None
        self.view_root = Toplevel(root)
        self.is_students = ui_attrs == UIType.Students.value

        # bind window close event to show previous window
        self.view_root.protocol("WM_DELETE_WINDOW", self.back_to_win)

        # vars for data input
        self.sv_name = StringVar()
        self.sv_age = StringVar()
        self.sv_program = StringVar()
        self.sv_gpa = StringVar()
        self.sv_gender = StringVar()
        self.sv_email = StringVar()
        self.sv_mobile = StringVar()

        self.bv_add_update_enabled = BooleanVar()
        self.bv_age_valid = BooleanVar()
        self.bv_gpa_valid = BooleanVar()
        self.bv_email_valid = BooleanVar()
        self.bv_mobile_valid = BooleanVar()

        def add_enabled_trace(_, __, ___):
            gpa_valid = True
            if self.is_students:
                gpa_valid = self.bv_gpa_valid.get()


            if self.bv_age_valid.get() and self.bv_email_valid.get() and self.bv_mobile_valid.get() and gpa_valid:
                # enable clicking buttons and set cursor to "point"
                self.add_button.config(state="normal", cursor="hand2")
                self.update_button.config(state="normal", cursor="hand2")
            else:
                # disable clicking buttons and set cursor to "arrow"
                self.add_button.config(state="disabled", cursor="arrow")
                self.update_button.config(state="disabled", cursor="arrow")

        # track changes and update accordingly
        self.bv_age_valid.trace("w", add_enabled_trace)
        self.bv_gpa_valid.trace("w", add_enabled_trace)
        self.bv_mobile_valid.trace("w", add_enabled_trace)
        self.bv_age_valid.trace("w", add_enabled_trace)

        # frame for containing buttons
        style = ttk.Style()
        style.configure("Background.TFrame", background=ui_attrs.background)
        style.configure("BorderOnComboBox.TCombobox", borderwidth=2, darkcolor="white", lightcolor="white", fieldbackground="white")

        # set window geometry and props
        self.view_root.title(ui_attrs.window_title)
        self.view_root.configure(bg=ui_attrs.background)
        self.view_root.grid_rowconfigure(0, weight=1)  # expand rows 1 and 2 to fill available size
        self.view_root.grid_rowconfigure(1, weight=1)
        self.view_root.columnconfigure(1, weight=1)  # expand column 1 to fill available size (table view column)
        self.view_root.minsize(1320, 620)  # set the min size of the window so the UI doesn't break

        self.frame = ttk.Frame(self.view_root, style="Background.TFrame", padding=(10, 20))
        self.frame.grid(row=1, column=0, sticky="nsew")

        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)

        # create add button and hook to db
        # adds new data into the database of [self.db]
        self.add_button = Button(
            self.frame,
            text="Add Details",
            font=(ui_attrs.font, 16),
            fg="white",
            bg=ui_attrs.add_bg,
            bd=1,
            command=self.add_student,
            cursor='hand2',
        )
        self.add_button.grid(row=0, column=0, sticky="ew")

        # create update button & hook to db
        # updates already existing data in [self.db]
        self.update_button = Button(
            self.frame,
            text="Update Details",
            font=(ui_attrs.font, 16),
            fg="white",
            bg=ui_attrs.update_bg,
            bd=1,
            command=self.update,
            cursor='hand2'
        )
        self.update_button.grid(row=0, column=1, sticky="ew")

        # create delete button & hook to db
        # deletes existing data in [self.db]
        Button(
            self.frame,
            text="Delete Details",
            font=(ui_attrs.font, 16),
            fg="white",
            bg=ui_attrs.delete_bg,
            bd=1,
            command=self.delete_details,
            cursor='hand2',
        ).grid(row=1, column=0, sticky="ew")

        # create clear button & hook to db
        # clears current inputs in window [self.name_input, self.age_input, ...]
        Button(
            self.frame,
            text="Clear Details",
            font=(ui_attrs.font, 16),
            fg="white",
            bg=ui_attrs.clear_bg,
            bd=1,
            command=self.clear,
            cursor='hand2',
        ).grid(row=1, column=1, sticky="ew")

        # go back to main page
        Button(
            self.frame,
            text='Back To Registration',
            bg=ui_attrs.back_bg, bd=2,
            fg="white",
            relief="solid",
            cursor='hand2',
            command=self.back_to_win
        ).grid(row=2, column=1, sticky="e")

        if self.is_students:
            self.show_stats_button = Button(
                self.frame,
                text='Show Stats',
                bg=ui_attrs.back_bg, bd=2,
                fg="white",
                relief="solid",
                cursor='hand2'
            )
            self.show_stats_button.grid(row=2, column=0, sticky="w")

        # apply vertical padding to all items in entries_frame
        for child in self.frame.winfo_children():
            child.grid_configure(padx=5, pady=5)

        self.entries_frame = ttk.Frame(self.view_root, style="Background.TFrame", padding=(10, 20))
        self.entries_frame.grid(row=0, column=0, sticky="nsew")

        # configure column 1 to stretch to fill available size
        self.entries_frame.grid_columnconfigure(1, weight=2)

        next_row = 0

        # toggles visibility of the table part of this window
        # basically minimizes to just the input fields
        self.toggle_vis_button = Button(
            self.entries_frame,
            text='Minimize',
            bg='white', bd=1,
            relief="solid",
            cursor='hand2',
            command=self.toggle_table_visibility
        )
        self.toggle_vis_button.grid(row=next_row, column=1, sticky="e")

        # set a "header bar" title
        Label(
            self.entries_frame,
            text=ui_attrs.title,
            font=(ui_attrs.font, 18, 'bold'),
            bg=ui_attrs.background,
            fg='white'
        ).grid(row=next_row, column=0, sticky="w")

        next_row += 1

        # from here down its just creating the input fields which
        # we are using to manage data in [self.db]
        name = Label(self.entries_frame, text='Name', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        name.grid(row=next_row, column=0, sticky="w")

        self.name_input = Entry(self.entries_frame, textvariable=self.sv_name, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.name_input.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        program = Label(self.entries_frame, text='Program', font=(ui_attrs.font, 16), bg=ui_attrs.background,
                        fg='white')
        program.grid(row=next_row, column=0, sticky="w")

        self.program_input = ttk.Combobox(
            self.entries_frame,
            textvariable=self.sv_program,
            width=18,
            font=(ui_attrs.font, 16),
            style="BorderOnComboBox.TCombobox"
        )
        self.program_input['values'] = available_programs
        self.program_input.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        if self.is_students:
            gpa = Label(self.entries_frame, text='GPA', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
            gpa.grid(row=next_row, column=0, sticky="w")

            # check if the gpa being input is a float and is between 0 and 5
            def validate_gpa(_, __, ___):
                g = self.sv_gpa.get()

                if check_float(g) and (0 <= float(g) <= 5 or float(g) == -1.0):
                    self.gpa_input.config(highlightcolor="white", highlightbackground="white")  # remove error border color
                    self.bv_gpa_valid.set(True)
                else:
                    self.gpa_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)  # show error border color
                    self.bv_gpa_valid.set(False)

            self.sv_gpa.trace('w', validate_gpa)  # monitor sv_gpa stringvar for changes and validate them

            self.gpa_input = Entry(self.entries_frame, textvariable=self.sv_gpa, width=20, font=(ui_attrs.font, 16))
            self.gpa_input.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        gender = Label(self.entries_frame, text='Gender', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white', highlightcolor="white", highlightbackground="white")
        gender.grid(row=next_row, column=0, sticky="w")

        self.gender_combo_row = ttk.Combobox(
            self.entries_frame,
            textvariable=self.sv_gender,
            width=18,
            font=(ui_attrs.font, 16),
            style="BorderOnComboBox.TCombobox"
        )
        self.gender_combo_row['values'] = ("Male", "Female")
        self.gender_combo_row.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        age = Label(self.entries_frame, text='Age', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        age.grid(row=next_row, column=0, sticky="w")

        def validate_age(_, __, ___):
            p = self.sv_age.get()

            if p.isdigit():
                self.age_input.config(highlightcolor="white", highlightbackground="white")  # remove error border color
                self.bv_age_valid.set(True)
            else:
                self.age_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)  # show error border color
                self.bv_age_valid.set(False)

        self.sv_age.trace('w', validate_age)  # monitor sv_age stringvar for changes and validate them

        self.age_input = Entry(self.entries_frame, textvariable=self.sv_age, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.age_input.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        email = Label(self.entries_frame, text='Email', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        email.grid(row=next_row, column=0, sticky="w")

        self.email_input = Entry(self.entries_frame, textvariable=self.sv_email, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.email_input.grid(row=next_row, column=1, sticky="ew")

        def validate_email(_, __, ___):
            p = self.sv_email.get()
            email_split = [x for x in p.split(".") if x != '']

            # check if email is formatted correctly
            if "@" in p and len(email_split) >= 2:
                self.email_input.config(highlightcolor="white", highlightbackground="white")  # remove error border color
                self.bv_email_valid.set(True)
            else:
                self.email_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)  # show error border color
                self.bv_email_valid.set(False)

        self.sv_email.trace('w', validate_email)  # monitor sv_email stringvar for changes and validate them

        next_row += 1

        mobile = Label(self.entries_frame, text='Mobile', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        mobile.grid(row=next_row, column=0, sticky="w")

        def validate_mobile(_, __, ___):
            p = self.sv_mobile.get()

            # check if the input is a number and is an actual phone number, very, very simplified check
            if p.isdigit() and (len(p) == 8 or len(p) == 11) and not p.startswith("+"):
                self.mobile_input.config(highlightcolor="white", highlightbackground="white")  # remove error border color
                self.bv_mobile_valid.set(True)
            else:
                self.mobile_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)  # show error border color
                self.bv_mobile_valid.set(False)

        self.sv_mobile.trace('w', validate_mobile)  # monitor sv_mobile stringvar for changes and validate them

        self.mobile_input = Entry(self.entries_frame, textvariable=self.sv_mobile, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.mobile_input.grid(row=next_row, column=1, sticky="ew")

        next_row += 1

        address = Label(self.entries_frame, text='Address: ', font=(ui_attrs.font, 16), bg=ui_attrs.background,
                        fg='white')
        address.grid(row=next_row, column=0, sticky="w")

        next_row += 1

        self.address_input = Text(self.entries_frame, width=30, height=2, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.address_input.grid(row=next_row, column=0, columnspan=2, sticky="ew")

        for child in self.entries_frame.winfo_children():
            child.grid_configure(pady=5)

        self.view_root.geometry("")  # clears sizing constraints and refreshes window size

    # hides or shows the table part of the window
    # as well as resizes the window to accommodate this change
    def toggle_table_visibility(self):
        if self.treeview.is_shown:
            self.toggle_vis_button.config(text="Maximize")
            self.treeview.hide()
            self.view_root.minsize(360, 620)  # so we can shrink the window further than normal
            self.view_root.geometry("")  # clears sizing constraints and refreshes window size
        else:
            self.toggle_vis_button.config(text="Minimize")
            self.treeview.show()
            self.view_root.minsize(1320, 620)  # reset
            self.view_root.geometry("")  # clears sizing constraints and refreshes window size

    # clears all input fields
    def clear(self):
        self.sv_name.set("")
        self.sv_program.set("")
        self.sv_gpa.set("")
        self.sv_age.set("")
        self.sv_gender.set("")
        self.sv_email.set("")
        self.sv_mobile.set("")
        self.address_input.delete(1.0, END)

    # show a small window displaying basic statistics of this student population
    def show_stats(self):
        # create a window and set its size
        stats = self.db.get_gpa_stats()
        window = Toplevel(self.root)
        window.title("Student GPA Statistics")
        window.geometry("445x450+0+0")
        window.resizable(False, False)

        # create a text frame
        frame = ttk.Frame(window, padding="10 10 10 10")
        frame.pack(fill="both", expand=True)

        # create text space
        bill_text = Text(
            frame,
            wrap="word",
            height=10,
            width=50,
            font=("Courier", 13),
            relief="sunken",
            bd=2
        )
        bill_text.pack(fill="both", expand=True)

        # set header font
        bill_text.tag_configure("header", font=("Courier", 16, "bold"))

        # insert data from dict
        bill_text.insert(END, "\n")
        bill_text.insert(END, " " * 10 + "GPA Statistics" + "\n\n", "header")

        # error case
        if len(stats.values()) == 0:
            bill_text.insert(END, "Student database is empty.\nNo statistics available.")
            return

        bill_text.insert(END, "Performance:\n")
        bill_text.insert(END, "-" * 12 + "\n")

        name_size = len("name")
        name_size_padding = name_size + 8  # total space that a student name can occupy
        start_gap = " " * 14  # gap from start of window
        bill_text.insert(END, start_gap + "ID    NAME" + " " * (name_size_padding - name_size) + "GPA\n")

        students_highest_gpa = stats.get("highest")
        student_name_highest = f"{students_highest_gpa[1].get("name"):.{name_size_padding - 1}}"
        student_highest_name_padding = name_size_padding - len(
            student_name_highest)  # padding after student name to GPA column

        # students_highest_gpa[0] is its ID
        # students_highest_gpa[1] is the actual values
        details_highest = f"{students_highest_gpa[0]:02d}    {student_name_highest}"  # truncate name
        start_gap_highest = " " * (len(start_gap) - len("Highest GPA:"))  # distance from : to ID column
        bill_text.insert(END,
                         "Highest GPA:" + start_gap_highest + details_highest + " " * student_highest_name_padding + f"{students_highest_gpa[1].get("gpa"):.2f}\n")

        student_lowest_gpa = stats.get("lowest")
        student_name_lowest = f"{student_lowest_gpa[1].get("name"):.{name_size_padding - 1}}"
        student_lowest_name_padding = name_size_padding - len(
            student_name_lowest)  # padding after student name to GPA column

        # same as students_highest_gpa
        details_lowest = f"{student_lowest_gpa[0]:02d}    {student_name_lowest}"  # truncate name
        start_gap_lowest = " " * (len(start_gap) - len("Lowest GPA:"))  # pad the distance from : to ID column
        bill_text.insert(END,
                         f"Lowest GPA:" + start_gap_lowest + details_lowest + " " * student_lowest_name_padding + f"{student_lowest_gpa[1].get("gpa"):.2f}\n\n")

        bill_text.insert(END, "Summary:\n")
        bill_text.insert(END, "-" * 17 + "\n")
        bill_text.insert(END, f"Average GPA: {stats.get("average"):.2f}\n")
        bill_text.insert(END, f"Passed: {stats.get("passed")}\n")
        bill_text.insert(END, f"Null GPA: {stats.get("null_grades")}\n\n")

        bill_text.insert(END, "Information:\n")
        bill_text.insert(END, "-" * 12 + "\n")

        #  change header and gap size
        start_gap = "NAME" + " " * 10
        # use name_size_padding just to align with previous header
        bill_text.insert(END, start_gap + "ID    PROGRAM" + " " * (name_size_padding - len("PROGRAM")) + "GPA\n\n")

        sorted_grades = stats.get("sorted_grades")
        # list all student grades in descending order (with info about student obv)
        for student_id, student in sorted_grades.items():
            program_padding_student = name_size_padding - len(
                student.get("program"))  # padding after student name to GPA column

            # truncate program to however many characters in between start of "program" and start of "gpa" columns
            details_student = f"{student_id:02d}    {student.get("program"):.{name_size_padding}}"

            student_name = f"{student.get("name"):.{8}}"
            start_gap_student = " " * (
                    len(start_gap) - len(student_name))  # distance from end of student name to ID column

            bill_text.insert(END,
                             student_name + start_gap_student + details_student + " " * program_padding_student + f"{student.get("gpa"):.2f}\n")

    # binds treeview and database to this window
    # should be called before anything is done with this view
    def bind(self, tv, db):
        self.treeview = tv
        self.db = db

        # bind show stats if this is a student table view
        if self.is_students:
            self.show_stats_button.config(command=self.show_stats)

    # gets all the data from a row selected by the user (on click)
    # and puts it into the respective input fields
    def get_data(self, _event):
        selected_row = self.treeview.tv.focus()

        # if user clicked on header bar tabs
        if selected_row == "":
            return

        data = self.treeview.tv.item(selected_row)
        self.row = data["values"]  # get data from table as list

        # assign data to input fields
        self.sv_name.set(self.row[1])
        self.sv_program.set(self.row[2])
        self.sv_gender.set(self.row[3])
        self.sv_age.set(self.row[4])
        self.sv_email.set(self.row[5])
        self.sv_mobile.set(self.row[6])
        self.address_input.delete(1.0, END)
        self.address_input.insert(END, self.row[7])

        if self.is_students:
            self.sv_gpa.set(self.row[8])

    # remove this row from [self.db]
    def delete_details(self):
        self.db.remove(self.row[0])
        self.clear()
        self.treeview.display_all()

    # checks if any of the input fields are empty
    # or the age is input as string
    def is_empty(self):
        first = (
                self.sv_name.get() == "" or self.sv_age.get() == 0 or not self.sv_age.get().isdigit() or self.sv_program.get() == ""
                or self.sv_email.get() == "" or self.sv_mobile.get() == "" or self.sv_gender.get() == ""
                or self.address_input.get(1.0, END) == "")

        if self.is_students:
            return first or not check_float(self.sv_gpa.get())
        else:
            return first

    # adds a student to [self.db]
    # checks if any field is empty, if it is we show error and do nothing
    # else we call sqlite's insert with our data
    def add_student(self):
        if self.is_empty():
            messagebox.showerror("Error", "Please fill all the entries")
            return

        self.db.insert(
            self.sv_name.get(),
            self.sv_program.get(),
            self.sv_gender.get(),
            self.sv_age.get(),
            self.sv_email.get(),
            self.sv_mobile.get(),
            self.address_input.get(1.0, END),
            self.sv_gpa.get()
        )

        # refresh tree view & clear inputs
        self.clear()
        self.treeview.display_all()

    # same as [self.add_student], but updates instead of creating new data
    def update(self):
        if self.is_empty():
            messagebox.showerror("Error", "Please fill all the entries")
            return

        self.db.update(
            self.row[0],
            self.sv_name.get(),
            self.sv_program.get(),
            self.sv_gender.get(),
            self.sv_age.get(),
            self.sv_email.get(),
            self.sv_mobile.get(),
            self.address_input.get(1.0, END),
            self.sv_gpa.get()
        )

        # refresh tree view & clear inputs
        self.clear()
        self.treeview.display_all()

    # minimizes this window and goes back to main view
    def back_to_win(self):
        self.view_root.withdraw()
        self.root.deiconify()


# andre - show the main window for the program 
class ManipWindow:
    def __init__(self, root, show_frame, switch_type, db, ui_attrs: UIAttributes):
        self.db = db
        self.root = root
        self.is_students = ui_attrs == UIType.Students.value

        #  defining variables that are used to store the input values from the user
        # ==== string variables students ========
        self.sv_name = StringVar()
        self.sv_age = StringVar()
        self.sv_program = StringVar()
        self.sv_gender = StringVar()
        self.sv_email = StringVar()
        self.sv_mobile = StringVar()

        self.bv_add_update_enabled = BooleanVar()
        self.bv_age_valid = BooleanVar()
        self.bv_email_valid = BooleanVar()
        self.bv_mobile_valid = BooleanVar()

        def add_enabled_trace(_, __, ___):
            if self.bv_age_valid.get() and self.bv_email_valid.get() and self.bv_mobile_valid.get():
                # enable clicking buttons and set cursor to "point"
                self.register_button.config(state="normal", cursor="hand2")
            else:
                # disable clicking buttons and set cursor to "arrow"
                self.register_button.config(state="disabled", cursor="arrow")

        # track changes and update accordingly
        self.bv_age_valid.trace("w", add_enabled_trace)
        self.bv_mobile_valid.trace("w", add_enabled_trace)
        self.bv_age_valid.trace("w", add_enabled_trace)

        self.root.minsize(430, 640)  # set the min size of the window so the UI doesn't break

        #  the root program properties
        # #===== Entries Frame =======
        style = ttk.Style()
        style.configure("Background.TFrame", background=ui_attrs.background)
        style.configure("BorderOnComboBox.TCombobox", borderwidth=2, darkcolor="white", lightcolor="white", fieldbackground="white")

        entries_frame = ttk.Frame(root, style="Background.TFrame", padding=(40, 20))
        entries_frame.pack(
            fill="both",
            expand=True,
            side="top"
        )
        self.entries_frame = entries_frame

        # configure column 1 to stretch to fill available size
        entries_frame.grid_columnconfigure(1, weight=2)

        #  creating the labels (items in the frames), here they are used to display texts
        title = Label(entries_frame, text=ui_attrs.title, font=(ui_attrs.font, 18, 'bold'), bg=ui_attrs.background, fg='white')
        title.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        name = Label(entries_frame, text='Name', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        name.grid(row=1, column=0, padx=(0, 40), sticky="w")

        #  the entry type allow the user to input values
        self.name_input = Entry(entries_frame, textvariable=self.sv_name, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.name_input.grid(row=1, column=1, sticky="ew")

        program = Label(entries_frame, text='Program', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        program.grid(row=2, column=0, padx=(0, 40), sticky="w")

        self.program_input = ttk.Combobox(
            entries_frame,
            textvariable=self.sv_program,
            width=18,
            font=(ui_attrs.font, 16),
            style="BorderOnComboBox.TCombobox"
        )
        self.program_input['values'] = available_programs
        self.program_input.grid(row=2, column=1, sticky="ew")

        gender = Label(entries_frame, text='Gender', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        gender.grid(row=3, column=0, padx=(0, 40), sticky="w")
        #  a combobox is a dropdown list with values, set the state for readonly to disable user modification
        self.gender_combo_row = ttk.Combobox(entries_frame, textvariable=self.sv_gender, width=18, font=(ui_attrs.font, 16), style="BorderOnComboBox.TCombobox")
        self.gender_combo_row['values'] = ("Male", "Female")
        self.gender_combo_row.grid(row=3, column=1, sticky="ew")

        age = Label(entries_frame, text='Age', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        age.grid(row=4, column=0, padx=(0, 40), sticky="w")

        # andre - function get called automatically whenever the sv_age is changed
        def validate_age(_, __, ___):
            # get the string var of age
            p = self.sv_age.get()
            # check if all given entries are digits
            if p.isdigit():
                self.age_input.config(highlightcolor="white", highlightbackground="white")  # remove error border
                self.bv_age_valid.set(True)
            else:
                self.age_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)  # show error border
                self.bv_age_valid.set(False)

        self.sv_age.trace('w', validate_age)  # monitor sv_age stringvar for changes and validate them

        self.age_input = Entry(entries_frame, textvariable=self.sv_age, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.age_input.grid(row=4, column=1, sticky="ew")

        email = Label(entries_frame, text='Email', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        email.grid(row=5, column=0, padx=(0, 40), sticky="w")

        # validate the email
        def validate_email(_, __, ___):
            p = self.sv_email.get()
            # split the input string by dot "."
            email_split = [x for x in p.split(".") if x != '']
            # validate the email regex (the presence of an @ and two dots separatd at least)
            if "@" in p and len(email_split) >= 2:
                # if valid remove the highlight button and enable the register button
                self.email_input.config(highlightcolor="white", highlightbackground="white")
                self.bv_email_valid.set(True)
            else:
                # if not highlight the button with red and disabele the register button
                self.email_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)
                self.bv_email_valid.set(False)

        self.sv_email.trace('w', validate_email)

        self.email_input = Entry(entries_frame, textvariable=self.sv_email, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.email_input.grid(row=5, column=1, sticky="ew")

        mobile = Label(entries_frame, text='Mobile', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        mobile.grid(row=6, column=0, padx=(0, 40), sticky="w")

        # validate the mobile number
        def validate_mobile(_, __, ___):
            p = self.sv_mobile.get()
            # check if the mobile nb format match the following props: all digists, 8 or 11 len without the + sign
            if p.isdigit() and (len(p) == 8 or len(p) == 11) and not p.startswith("+"):
                self.mobile_input.config(highlightcolor="white", highlightbackground="white")
                self.bv_mobile_valid.set(True)
            else:
                self.mobile_input.config(highlightcolor="red", highlightbackground="red", highlightthickness=2)
                self.bv_mobile_valid.set(False)

        self.sv_mobile.trace('w', validate_mobile)

        self.mobile_input = Entry(entries_frame, textvariable=self.sv_mobile, width=20, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.mobile_input.grid(row=6, column=1, sticky="ew")

        address = Label(entries_frame, text='Address: ', font=(ui_attrs.font, 16), bg=ui_attrs.background, fg='white')
        address.grid(row=7, column=0, padx=(0, 40), sticky="w")
        #  the type text allows the use of width and height as properties
        self.address_input = Text(entries_frame, width=30, height=2, font=(ui_attrs.font, 16), highlightcolor="white", highlightbackground="white")
        self.address_input.grid(row=8, column=0, sticky="ew", columnspan=2)

        # apply vertical padding to all items in entries_frame
        for child in entries_frame.winfo_children():
            child.grid_configure(pady=5)

        # =======Buttons Frame==========
        #  creating the frame for the buttons
        btn_frame = ttk.Frame(root, padding=(40, 10, 40, 40), style="Background.TFrame")
        btn_frame.pack(
            fill="x",
            side="bottom"
        )
        self.button_frame = btn_frame

        self.register_button = Button(
            btn_frame,
            text="Register Now!",
            width=28,
            height=2,
            font=(ui_attrs.font, 16),
            cursor='hand2',
            fg="white",
            bg="#16a085",
            bd=1,
            command=self.add_student  # the register button use the same functions as the add_btn
        )
        self.register_button.pack(fill="both", expand=True)

        Button(
            btn_frame,
            text="Manage",
            width=28,
            height=2,
            font=(ui_attrs.font, 16),
            cursor='hand2',
            fg="white",
            bg="#16a085",
            bd=1,
            command=show_frame
            #  call the function that create the toplevel (subwindow) database manipulation for the root (main window)
        ).pack(fill="both", expand=True)

        Button(
            btn_frame,
            text="Switch Type",
            width=28,
            height=2,
            font=(ui_attrs.font, 16),
            cursor='hand2',
            fg="white",
            bg="#16a085",
            bd=1,
            command=switch_type  # switch between students,profs,dir windows
        ).pack(fill="both", expand=True)

    #  check if one of the entries is empty return true, else return false
    def is_empty(self):
        return (self.name_input.get() == "" or self.age_input.get() == "" or self.program_input.get() == ""
                or self.email_input.get() == "" or self.mobile_input.get() == "" or self.gender_combo_row.get() == ""
                or self.address_input.get(1.0, END) == "")

    #  if one or more of the entries are empty stop, else get the values stored in string variables and pass them to the insert function
    def add_student(self):
        if self.is_empty():
            messagebox.showerror("Error", "Please fill all the entries")
            return
        # if the seletcted type is the student window, add -1 in the gpa
        new_id = self.db.insert(
            self.name_input.get(),
            self.program_input.get(),
            self.gender_combo_row.get(),
            self.age_input.get(),
            self.email_input.get(),
            self.mobile_input.get(),
            self.address_input.get(1.0, END),
            -1
        )

        self.clear()  # clear the entries' box after inserting

        #  if this is a student registering show them the invoice
        if self.is_students:
            display_student_bill(self.root, new_id)

    #  close the window completely
    def destroy_window(self):
        self.clear()
        self.root = None
        self.entries_frame.destroy()
        self.button_frame.destroy()

    #  set the string variables to empty "" in order to clear what is inside the entries
    def clear(self):
        self.sv_name.set("")
        self.sv_age.set("")
        self.sv_program.set("")
        self.sv_email.set("")
        self.sv_mobile.set("")
        self.sv_gender.set("")
        self.address_input.delete(1.0, END)
