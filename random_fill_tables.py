import sqlite3

from faker import Faker
import random
import os

from WindowUI import available_programs
from directors_db import DirectorsDatabase
from professors_db import ProfessorsDatabase
from students_db import StudentsDatabase, Database

faker = Faker("en_US") # specify locale for faker to use (just the language the data will be in)
genders = ["Male", "Female"]

# mouhanad - create or fetches a database
def setup_database():
    # user chooses between the 3 databases available or exits the program
    print("""
    The following database types are available:
        1 - Students
        2 - Professors
        3 - Directors
        
        0 - Exit this program
    """)

    # try to parse the db type
    try:
        db_type = int(input("Enter database type (default=1): "))
    except ValueError:
        return None

    # exit if db type is invalid
    if db_type not in range(0,4):
        print("Invalid database type! Exiting...")
        return None

    # exit if user chose to do so
    if db_type == 0:
        return None

    db: Database = StudentsDatabase() # specify type as [Database] to guarantee only shared functions
    if db_type == 2:
        db = ProfessorsDatabase()
    elif db_type == 3:
        db = DirectorsDatabase()

    return db

# mouhanad - generate a new record
def generate_record(db):
    gender = random.choice(genders) # choose a gender

    # assign male or female name based on gender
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
    number = faker.unique.numerify(text='70######') # generate unique phone number using faker
    address = faker.address().replace('\n', ', ') # generate an address using faker (we replace newlines so its better suited for the UI)

    # insert new data into db
    db.insert(
        f"{first_name} {last_name}", program, gender, age, email, number,address,
        round(random.uniform(1.0, 4.0), 2) # gpa
    )

# mouhanad - generate and insert [num_students] into the db
def generate_n_records(db, n):
    print(f"Generating {n} records...")

    try:
        for _ in range(n):
            generate_record(db) # generate new data and add it to db

        print(f"Successfully inserted {n} records into the database.")
    except sqlite3.Error as e: # catch sqlite error (failure to write, etc)
        print(f"An error occurred during insertion: {e}")

# mouhanad - entry point
def main():
    db = None

    try:
        # set up the database, if user chose to exit just return here
        db = setup_database()
        if not db:
            return

        count = int(input("Enter the number of records to generate: "))
        print("")

        # if the db already exists, clear it
        db_exists = os.path.exists(db.name)
        if db_exists:
            print(f"Database {db.name} already exists, overwriting...")
            items = db.fetch()
            for (item_id, *_) in items: # (item_id, *_) just unpacks the first item which is the row id, ignoring others
                db.remove(item_id)

        # start inserting the new data
        generate_n_records(db, count)

    # catch errors
    except sqlite3.Error as e:
        print(f"\nDatabase error: {e}")
    except ValueError as e:
        print(f"\nInput error: {e}")
    # when done, close this db connection
    finally:
        if db:
            db.close()

main()