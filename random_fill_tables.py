import sqlite3

from faker import Faker
import random
import os

from WindowUI import available_programs
from directors_db import DirectorsDatabase
from professors_db import ProfessorsDatabase
from students_db import StudentsDatabase, Database

faker = Faker("en_US") 
genders = ["Male", "Female"]


def setup_database():
    
    print("""
    The following database types are available:
        1 - Students
        2 - Professors
        3 - Directors
        
        0 - Exit this program
    """)

    
    try:
        db_type = int(input("Enter database type (default=1): "))
    except ValueError:
        return None

    # exit if db type is invalid
    if db_type not in range(0,4):
        print("Invalid database type! Exiting...")
        return None

    
    if db_type == 0:
        return None

    db: Database = StudentsDatabase() 
    if db_type == 2:
        db = ProfessorsDatabase()
    elif db_type == 3:
        db = DirectorsDatabase()

    return db


def generate_record(db):
    gender = random.choice(genders) 

    
    if gender == "Male":
        first_name = faker.first_name_male()
        last_name = faker.last_name_male()
    else:
        first_name = faker.first_name_female()
        last_name = faker.last_name_female()

    program = random.choice(available_programs)

    age = random.randint(25, 60)
    if db.is_students:
        age = random.randint(18, 25)

    email = first_name + "." + last_name + f"{random.randint(000, 999):03}@university.com"
    number = faker.unique.numerify(text='70######') 
    address = faker.address().replace('\n', ', ') 

    
    db.insert(
        f"{first_name} {last_name}", program, gender, age, email, number,address,
        round(random.uniform(1.0, 4.0), 2) 
    )


def generate_n_records(db, n):
    print(f"Generating {n} records...")

    try:
        for _ in range(n):
            generate_record(db) 
        print(f"Successfully inserted {n} records into the database.")
    except sqlite3.Error as e: 
        print(f"An error occurred during insertion: {e}")


def main():
    db = None

    try:
        
        db = setup_database()
        if not db:
            return

        count = int(input("Enter the number of records to generate: "))
        print("")

       
        db_exists = os.path.exists(db.name)
        if db_exists:
            print(f"Database {db.name} already exists, overwriting...")
            items = db.fetch()
            for (item_id, *_) in items: 
                db.remove(item_id)

        
        generate_n_records(db, count)

    
    except sqlite3.Error as e:
        print(f"\nDatabase error: {e}")
    except ValueError as e:
        print(f"\nInput error: {e}")
    
    finally:
        if db:
            db.close()

main()