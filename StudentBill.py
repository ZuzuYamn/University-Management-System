import random
from tkinter import Toplevel, END, Text, ttk, messagebox, Button
from students_db import StudentsDatabase

# joseph - shows a receipt/invoice of university fees for student
def display_student_bill(root, student_id):
    students_db = StudentsDatabase()                            #Create the db class and connect it to students.db
    students_dict = students_db.get_props()                     #Store all the students data in the dictionary students_dict

    program_fee = 14000000.00
    tax = 200000.00

    if students_dict:                                           #If ID in db , 
        student_profile = students_dict.get(student_id)         #Get the student's ID from the db
        student_name = student_profile.get('name', 'N/A')       #Retrieve the value of the key 'name', if key not found , return N/A
        student_program = student_profile.get('program', 'N/A') #Retrieve the value of key 'program' , if not found , return N/A
        student_mobile = student_profile.get('mobile', 'N/A')   #Retrieve the value of key 'mobile' , if not fiund , return N/A
    else:                                                       #If ID not found , print error
        messagebox.showerror("Not Found", "Ensure that the given ID is Valid!")
        return

    window = Toplevel(root)                                     #Create a new window for the receipt
    window.title("Registration Invoice")                        #Window title
    window.geometry("445x355+0+0")                              #Size : width x height + X + Y  (X and Y are the initial position of the window relative to the screen)
    window.resizable(False, False)                              #Disable resizing of the window

    frame = ttk.Frame(window, padding="10 10 10 60")            #Create a container inside the window , and appliing padding
    frame.pack(fill="both", expand=True)                        #Make the frame fill the entire space in the window

    bill_text = Text(                                           #Create a multi-line text to display
        frame,
        wrap="word",                                            #to make text wrap at word boundaries
        height=10,                                              #Set height
        width=50,                                               #Set width
        font=("Courier", 10),                                   #Set the font
        relief="sunken",
        bd=2
    )
    bill_text.pack(fill="both", expand=True)                    #Make the text fill all available spaces in the frame

    bill_text.tag_configure("header", font=("Courier", 12, "bold")) #define a style to display text in bold

    #Receipt:
    name = "Registration Invoice"
    separator = "===================================================="
    header_line = "Program               TAX             Price"

    bill_text.insert(END, "\n")
    bill_text.insert(END, " " * 11 + name + "\n\n", "header")

    invoice_id = random.randint(10000, 99999)                   #Generate a random number
    bill_text.insert(END, f"Invoice ID: {invoice_id}\n\n")      #add the random invoice id to the bill
    bill_text.insert(END, f"File Number: {student_id}\n")       #add the student id to the bill
    bill_text.insert(END, f"Student Name: {student_name}\n")    #add the student name to the bill
    bill_text.insert(END, f"Phone Number: {student_mobile}\n")  #add the student number to the bill
    bill_text.insert(END, separator + "\n\n")
    bill_text.insert(END, header_line + "\n")
    bill_text.insert(END, separator + "\n")

    program_fee_formatted = f"{program_fee:,.2f}"               #Formate the program fees as astring
    tax_formatted = f"{tax:,.2f}"                               #Formate the tax fees as a string
    total = program_fee + tax                                   # calculate Total fees
    total_formatted = f"{total:,.2f}"                           #Formate the total as a string

    desc_len = len(student_program)                             #Saves the number of character of the program
    padding = (len(header_line)) // 2 - desc_len                #Calculate the required whitespace for aligning the program name in the middle

    bill_text.insert(END, f"{student_program}{' ' * padding} {tax_formatted}      {program_fee_formatted.rjust(10)}\n\n")   #Insert line items

    bill_text.insert(END, "\n" + separator + "\n")              
    bill_text.insert(END, f"TOTAL:{' ' * (len(header_line) - len(total_formatted))}  {total_formatted}\n")      #insert the total $
    bill_text.insert(END, separator)

    bill_text.config(state="disabled")                          #Disabling that the user can edit the bill

    Button(                                                     #Create a button
        frame,
        text="Print",
        width=4,
        height=1,
        font=('Calibri', 16),
        cursor='hand2',
        fg="black",
        bg="#CCCCCC",
        bd=1,
        command=lambda: print_invoice(bill_text.get(0.0, END), invoice_id)      #When button is clicked, lambda calls the fnction print_invoice
    ).place(x=170, y=295)                                       #Manage button position

# joseph: print the displayed text into a file
def print_invoice(text, invoice_id):
    try:                                                        #start a try block to monitor file operations for potential errors
        file = open(f"{invoice_id}.txt", "x")                   #Open the file
        file.write(text)                                        #write the receipt in the file
        messagebox.showinfo("Print Successful!", f"Invoice was saved to {invoice_id}.txt")  #pop up message
    except FileExistsError as e:
        print("Error printing invoice: ", e)                    #Print an error
        messagebox.showerror("Print Error!", "File already exists.")    #Pop up the error message