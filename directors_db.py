import sqlite3

from students_db import Database


class DirectorsDatabase(Database):
    #naim - connect to the database and make sure the table directors exists
    def __init__(self):
        super().__init__()

        self.name = "directors.db"
        self.connection = sqlite3.connect(self.name) #naim - connect to the database file
        self.cursor = self.connection.cursor()   # naim - a cursor object to execute SQL commands

        sql = """
        CREATE TABLE IF NOT EXISTS directors(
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


    def insert(self, name, age, program, email, gender, mobile, address, _):#naim - inserts a new director record into the directors table
        self.cursor.execute("insert into directors values (NULL,?,?,?,?,?,?,?)",
                            (name, age, program, email, gender, mobile, address))
        self.connection.commit()

    #naim - fetches all records from the directors table.
    def fetch(self):
        self.cursor.execute("SELECT * FROM directors") # naim - selects all columns and rows
        rows = self.cursor.fetchall()                  # naim - fetch all the results
        return rows

    #naim - this function removes a director record based on his id
    def remove(self, _id):
        self.cursor.execute("delete from directors where id=?", (_id,)) # naim - Deletes the row where the id matches
        self.connection.commit()


    #naim - this function updates an existing director record based on their id  with new values
    def update(self, _id, name, age, program, email, gender, mobile, address, _):
        self.cursor.execute("update directors set name=?,age=?,program=?,email=?,gender=?,mobile=?,address=? where id=?",
                            (name, age, program, email, gender, mobile, address, _id))
        self.connection.commit()

    #naim - close this db
    def close(self):
        self.cursor.close()
        self.connection.close()
