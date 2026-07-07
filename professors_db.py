import sqlite3

from students_db import Database


class ProfessorsDatabase(Database):
    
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

        self.cursor.execute(sql) 
        self.connection.commit()    
    
    def insert(self, name, age, program, email, gender, mobile, address, _): 
        self.cursor.execute("insert into profs values (NULL,?,?,?,?,?,?,?)",
                            (name, age, program, email, gender, mobile, address))
        self.connection.commit()

    def fetch(self): 
        self.cursor.execute("SELECT * FROM profs") 
        rows = self.cursor.fetchall()              
        return rows

    
    def remove(self, _id):
        self.cursor.execute("delete from profs where id=?", (_id,)) 
        self.connection.commit()

   
    def update(self, _id, name, age, program, email, gender, mobile, address, _):
        self.cursor.execute("update profs set name=?,age=?,program=?,email=?,gender=?,mobile=?,address=? where id=?",
                            (name, age, program, email, gender, mobile, address, _id))
        self.connection.commit()

    
    def close(self):
        self.cursor.close()
        self.connection.close()