import sqlite3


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
    
    def __init__(self):
        super().__init__()
        self.name = "students.db"
        self.connection = sqlite3.connect(self.name) 
        self.cursor = self.connection.cursor() 
        self.is_students = True
        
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

        self.cursor.execute(sql) 
        self.connection.commit() 

    def insert(self, name, program, gender, age, email, mobile, address, gpa):
        self.cursor.execute("insert into students values (NULL,?,?,?,?,?,?,?,?)",
                            (name, program, gender, age, email, mobile, address, gpa))
        self.connection.commit()

        return self.cursor.lastrowid

   
    def fetch(self):
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        
        return rows

    
    def remove(self, _id):
        self.cursor.execute("delete from students where id=?", (_id,)) 
        self.connection.commit()


    def update(self, _id, name, program, gender, age, email, mobile, address, gpa):
        self.cursor.execute("update students set name=?,program=?,gender=?,age=?,email=?,mobile=?,address=?,gpa=? where id=?",
                            [name, program, gender, age, email, mobile, address, gpa, _id])
        self.connection.commit()

    
    def close(self):
        self.cursor.close()
        self.connection.close()

    
    def get_props(self):
        student_dict = {}
        
        connection = self.connection
        cursor = self.cursor

        
        try:
            connection.row_factory = sqlite3.Row 
            query = f"SELECT id, name, program, mobile FROM students" 
            cursor.execute(query)
            rows = cursor.fetchall() 

          
            def mapper(row):
                return row[0], dict((("name", row[1]), ("program", row[2]), ("mobile", row[3])))

           
            student_dict = dict(list(map(mapper, rows)))

        except sqlite3.Error as e:
            print(f"Database error occurred: {e}")

        return student_dict

    def get_gpa_stats(self):
        average = 0
        student_dict = {}
        not_null_grades = {}

        connection = self.connection
        cursor = self.cursor

        try:
            connection.row_factory = sqlite3.Row
            query = f"SELECT id, name, gpa, program FROM students"
            cursor.execute(query)
            rows = cursor.fetchall()

            def mapper(row):
                return row[0], dict((("name", row[1]), ("gpa", row[2]), ("program", row[3])))

            student_dict = dict(list(map(mapper, rows)))

            not_null_grades = { key: value for key, value in student_dict.items() if value.get("gpa") >= 0.0 }

            if len(not_null_grades.values()) != 0:
                average = sum(value.get("gpa") for value in not_null_grades.values()) / len(not_null_grades.values())

        except sqlite3.Error as e:
            print(f"Database error occurred: {e}")

        passed = { key: value for key, value in not_null_grades.items() if value.get("gpa") >= 2.0 }
        passed_formatted = f"{len(passed)}/{len(not_null_grades)}" 

        sorted_dict = sorted(not_null_grades.items(), key=lambda student: student[1].get("gpa"), reverse=True)
        sorted_grades = { key: value for key, value in sorted_dict } 

        key_list = list(sorted_grades.keys()) 
        highest_gpa = (key_list[0], sorted_grades[key_list[0]])

        last_key = len(key_list) - 1
        lowest_gpa = (key_list[last_key], sorted_grades[key_list[last_key]])

        return dict((
            ("average", average),
            ("highest", highest_gpa), ("lowest", lowest_gpa),
            ("passed", passed_formatted),
            ("null_grades", len(student_dict.values()) - len(not_null_grades.values())),
            ("sorted_grades", sorted_grades)
        ))