Good morning! 

First we will explain how to run the code and how to use the program, and then the libraries used and their modules.

# Running the code:

## Main Program:
Execute the following command in terminal to run the program:

**[Windows]** \
`python -u ".\\main.py"`

**[Linux]** \
`python3 ./main.py`

## Random Generate Script
### Dependencies and Running:
* Windows
  * `python -m venv venv`
  * `.\venv\Scripts\activate.bat`
  * `.\venv\Scripts\pip.exe install faker`
  * `.\venv\Scripts\python -u ".\random_fill_tables.py"`
* Linux
  * `python3 -m venv .`
  * `source bin/activate`
  * `pip3 install faker`
  * `python3 ./random_fill_tables.py`


# Guide through the code:

## The Main Window:
Register Now button: You will add the filled in data to a database and then get a receipt if registering a student.

Switch button : Switch between the three types : students, professors, and directors.

Manage button: Allows you to open a window that allow the manipulation of database

## The Database Window:
**[For all windows]**
* Minimize and Maximize buttons manipulate the geometry of the window
* Fill in the details and press add details to add the info to the database
* Use the clear button to clear all entries.
* Delete button removes the selected row from the database.
* To update the selected row with new info, use the update button.
* "Back To Registration" button minimizes the database window and returns you to the main window.
* Click on any detail in the table and the entries on the left will be filled with the corresponding data

**[For students window only]**
* If a student is newly registered, their GPA will be set to -1 and won't be counted as part of the statistics.
* The button "show stats" gets the GPAs of all the students, displays the class average, the number of students who passed, the highest and lowest GPA with the student info, as well as the entire db summarized and sorted from highest to lowest GPA.

# Libraries
For the next part, we will introduce a small introduction to the used libraries (tkinter, random, sqlite3, enum);

## TKinter Library:

### Window creation:
#### ***function_name() => description***

* TK () => creates the main window
* title() => sets the title of the window
* geometry() => set the intital height and width of the window
* mainloop() => start the event loop (essential for events listening, like a click) and keep the window display till the user close it

### Controls:
#### ***Control => description*** (common properties)

* Label => used to display texts or images (text, font, bg)
* Button => used to display a button (text, command)
* Entry => Display a text box for the user input (textvariable)
* Text => Display a multi-line text box for the user input (width, height)
* Frame => A rectangle that holds the controls of a window

### Event handling:
#### ***function_name() => description***

* .bind(event, function) => handle events based on their incoming type
* .get() => used on Entry or Text to retrieve the current value
* .set() => used on string variables to change the value displayed

### random:
* .randint() => used to select a random integer between two given values

### sqlite3:
#### ***function_name() => description***

* #### connections:
  * .connect() => establish the connection to the database file specified by a path
  * .close() => closes the database connection
  * .commit() => saves any changes 
  * .rollback() => reverts any changes
* #### execution:
  * .cursor() => creates a new cursor object to execute SQL queries
  * .execute() => execute an SQL query
* #### fetching:
  * .fetchall() => retrieve all rows from database
  * .row_factory => determines the type of object that will be returned for each row
  * .rowcount => returns the number of rows that were modified
  * .lastrowid => returns the row id of the last row that the cursor inserted

### faker
#### function_name() => description
* #### faker
  * Faker("en_US") => inits the Faker class with the "en_US" locale (english scheme)
  * first_name_[fe]male() => generates a [fe]male first name
  * last_name_[fe]male() => generates a [fe]male last name
  * address() => generates an address (eg: 1130 Arroyo Vista, Albuquerque, New Mexico)
* #### faker.unique
  * numerify(text='template') => generates a unique number using the template provided

## Enum:
class UIType(Enum) => it defines an enumeration bounded to unique values \
This helps manage UI properties for different windows while allowing the usage of a single UI renderer class 


Thanks for your time! Enjoy! - By English-Group #2

# Previews:
|                                          |                                            |
|------------------------------------------|--------------------------------------------|
| ![main window](previews/main_window.png) | ![stats window](previews/stats_window.png) |

|                                            |
|:------------------------------------------:|
| ![table window](previews/table_window.png) |

## Group Info:
* Group class: English
* Group number: 2
* Member Info:

| Name         | Id  |
|:-------------|:---:|
|Andre Dib     |61620|
|Mohannad Masreh|61984|
|Naiim Estephan|62243|
|Joseph Yammine|61548|
|Daniela Abdo  |61654|
