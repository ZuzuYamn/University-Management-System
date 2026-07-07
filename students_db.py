import sqlite3

#naim - default class that define all needed methods
class Database:
    def __init__(self):
        self.name = ""
        self.connection = None
        self.cursor = None
        self.is_students = False

    def insert(self, name, program, gender, age, email, mobile, address, gpa):
        raise NotImplementedError("Method insert is not implemented")
    def fetch(self):
        raise NotImplementedError("Method fetch is not implemented")
    def remove(self, _id):
        raise NotImplementedError("Method remove is not implemented")
    def update(self, _id, name, program, gender, age, email, mobile, address, gpa):
        raise NotImplementedError("Method update is not implemented")
    def close(self):
        raise NotImplementedError("Method close is not implemented")

class StudentsDatabase(Database):
    #naim - connect to the database and make sure the table students exists
    def __init__(self):
        super().__init__()
        self.name = "students.db"
        self.connection = sqlite3.connect(self.name) #naim - connect to the database file
        self.cursor = self.connection.cursor() # naim - a cursor object to execute SQL commands
        self.is_students = True # naim - only define here since its False by default
        
        sql = """
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER Primary Key,
            name text,
            program text,
            gender text,
            age int,
            email text,
            mobile text,
            address text,
            gpa real
        )
        """

        self.cursor.execute(sql) # naim - create the table or ignore if already present
        self.connection.commit() # naim - save the changes

    def insert(self, name, program, gender, age, email, mobile, address, gpa):#naim - inserts a new director record into the students table
        self.cursor.execute("insert into students values (NULL,?,?,?,?,?,?,?,?)",
                            (name, program, gender, age, email, mobile, address, gpa))
        self.connection.commit()

        return self.cursor.lastrowid

    #naim - fetches all records from the students table.
    def fetch(self):
        self.cursor.execute("SELECT * FROM students")# naim - selects all columns and rows
        rows = self.cursor.fetchall() # naim - fetch all the results
        
        return rows

    #naim - this function removes a student record based on his id
    def remove(self, _id):
        self.cursor.execute("delete from students where id=?", (_id,)) # naim - Deletes the row where the id matches
        self.connection.commit()

    #naim - this function updates an existing student record based on their id  with new values
    def update(self, _id, name, program, gender, age, email, mobile, address, gpa):
        self.cursor.execute("update students set name=?,program=?,gender=?,age=?,email=?,mobile=?,address=?,gpa=? where id=?",
                            [name, program, gender, age, email, mobile, address, gpa, _id])
        self.connection.commit()

    #naim - close this db
    def close(self):
        self.cursor.close()
        self.connection.close()

    # daniela - returns a dictionary mapping a student's id to that student's properties (name, program, and mobile number)
    def get_props(self):
        student_dict = {}
        # make connection to db
        connection = self.connection
        cursor = self.cursor

        # catch errors so they don't crash app
        try:
            connection.row_factory = sqlite3.Row # use an sqlite row as the returned type
            query = f"SELECT id, name, program, mobile FROM students" # query for these props
            cursor.execute(query)
            rows = cursor.fetchall() # get all props that match the query

            # map each row to a tuple item so we can use it to make a dict
            def mapper(row):
                return row[0], dict((("name", row[1]), ("program", row[2]), ("mobile", row[3])))

            # transform to dictionary
            student_dict = dict(list(map(mapper, rows)))

        except sqlite3.Error as e:
            print(f"Database error occurred: {e}")

        return student_dict

    # daniela - return the gpa statistics data
    # we have the average, highest and lowest gpas in this db
    # as well as the number of students who passed, how many null grades
    # and the student list sorted from highest gpa to lowest
    def get_gpa_stats(self):
        average = 0
        student_dict = {}
        not_null_grades = {}

        # make sqlite connection
        connection = self.connection
        cursor = self.cursor

        # catch any sqlite errors
        try:
            connection.row_factory = sqlite3.Row
            query = f"SELECT id, name, gpa, program FROM students"
            cursor.execute(query)
            rows = cursor.fetchall()

            # map each row to a tuple item so we can use it to make a dict
            def mapper(row):
                return row[0], dict((("name", row[1]), ("gpa", row[2]), ("program", row[3])))

            # transform to dictionary
            student_dict = dict(list(map(mapper, rows)))

            # get a dictionary of grades (and associated students) that arent null (-1)
            not_null_grades = { key: value for key, value in student_dict.items() if value.get("gpa") >= 0.0 }

            # if the list isn't empty we get the average
            # (empty check because we would be dividing by zero otherwise)
            if len(not_null_grades.values()) != 0:
                average = sum(value.get("gpa") for value in not_null_grades.values()) / len(not_null_grades.values())

        except sqlite3.Error as e:
            print(f"Database error occurred: {e}")

        # the minimum passing gpa is 2.0, so we get all those that are equal or higher
        passed = { key: value for key, value in not_null_grades.items() if value.get("gpa") >= 2.0 }
        passed_formatted = f"{len(passed)}/{len(not_null_grades)}" # display as fraction

        # sort using a custom function
        sorted_dict = sorted(not_null_grades.items(), key=lambda student: student[1].get("gpa"), reverse=True)
        sorted_grades = { key: value for key, value in sorted_dict } # make into a dictionary

        key_list = list(sorted_grades.keys()) # so we can easily get the highest and lowest gpas
        highest_gpa = (key_list[0], sorted_grades[key_list[0]])

        last_key = len(key_list) - 1
        lowest_gpa = (key_list[last_key], sorted_grades[key_list[last_key]])

        # return another dictionary with all our props
        return dict((
            ("average", average),
            ("highest", highest_gpa), ("lowest", lowest_gpa),
            ("passed", passed_formatted),
            ("null_grades", len(student_dict.values()) - len(not_null_grades.values())),
            ("sorted_grades", sorted_grades)
        ))