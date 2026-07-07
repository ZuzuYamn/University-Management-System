import sqlite3

from students_db import Database


class ProfessorsDatabase(Database):
    #naim - connect to the database and make sure the table profs exists
    def __init__(self):
        super().__init__()

        self.name = "professors.db"
        self.connection = sqlite3.connect(self.name)
        self.cursor = self.connection.cursor()
        
        sql = """
        CREATE TABLE IF NOT EXISTS profs(
            id INTEGER Primary Key,
            name text,
            age text,
            program text,
            email text,
            gender text,
            mobile text,
            address text
        )
        """

        self.cursor.execute(sql) # naim - create the table or ignore if already present
        self.connection.commit()     # naim - save the changes

    #naim - fetches all records from the profs table.
    def insert(self, name, age, program, email, gender, mobile, address, _): #naim - inserts a new professor record into the profs table
        self.cursor.execute("insert into profs values (NULL,?,?,?,?,?,?,?)",
                            (name, age, program, email, gender, mobile, address))
        self.connection.commit()

    def fetch(self): # naim - get all professors in table
        self.cursor.execute("SELECT * FROM profs") # naim - selects all columns and rows
        rows = self.cursor.fetchall()              # naim - fetch all the results
        return rows

    #naim - this function removes a professor record based on his id
    def remove(self, _id):
        self.cursor.execute("delete from profs where id=?", (_id,)) # naim - Deletes the row where the id matches
        self.connection.commit()

    #naim - this function updates an existing professor record based on their id  with new values
    def update(self, _id, name, age, program, email, gender, mobile, address, _):
        self.cursor.execute("update profs set name=?,age=?,program=?,email=?,gender=?,mobile=?,address=? where id=?",
                            (name, age, program, email, gender, mobile, address, _id))
        self.connection.commit()

    #naim - close this db
    def close(self):
        self.cursor.close()
        self.connection.close()