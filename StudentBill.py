import random
from tkinter import Toplevel, END, Text, ttk, messagebox, Button
from students_db import StudentsDatabase


def display_student_bill(root, student_id):
    students_db = StudentsDatabase()                            
    students_dict = students_db.get_props()                     

    program_fee = 14000000.00
    tax = 200000.00

    if students_dict:                                            
        student_profile = students_dict.get(student_id)         
        student_name = student_profile.get('name', 'N/A')       
        student_program = student_profile.get('program', 'N/A') 
        student_mobile = student_profile.get('mobile', 'N/A')   
    else:                                                       
        messagebox.showerror("Not Found", "Ensure that the given ID is Valid!")
        return

    window = Toplevel(root)                                     
    window.title("Registration Invoice")                        
    window.geometry("445x355+0+0")                              
    window.resizable(False, False)                              

    frame = ttk.Frame(window, padding="10 10 10 60")            
    frame.pack(fill="both", expand=True)                        

    bill_text = Text(                                          
        frame,
        wrap="word",                                            
        height=10,                                              
        width=50,                                           
        font=("Courier", 10),                                   
        relief="sunken",
        bd=2
    )
    bill_text.pack(fill="both", expand=True)                    

    bill_text.tag_configure("header", font=("Courier", 12, "bold")) 

    #Receipt:
    name = "Registration Invoice"
    separator = "===================================================="
    header_line = "Program               TAX             Price"

    bill_text.insert(END, "\n")
    bill_text.insert(END, " " * 11 + name + "\n\n", "header")

    invoice_id = random.randint(10000, 99999)                   
    bill_text.insert(END, f"Invoice ID: {invoice_id}\n\n")      
    bill_text.insert(END, f"File Number: {student_id}\n")       
    bill_text.insert(END, f"Student Name: {student_name}\n")    
    bill_text.insert(END, f"Phone Number: {student_mobile}\n")  
    bill_text.insert(END, separator + "\n\n")
    bill_text.insert(END, header_line + "\n")
    bill_text.insert(END, separator + "\n")

    program_fee_formatted = f"{program_fee:,.2f}"               
    tax_formatted = f"{tax:,.2f}"                               
    total = program_fee + tax                                   
    total_formatted = f"{total:,.2f}"                           

    desc_len = len(student_program)                            
    padding = (len(header_line)) // 2 - desc_len                
    bill_text.insert(END, f"{student_program}{' ' * padding} {tax_formatted}      {program_fee_formatted.rjust(10)}\n\n")   

    bill_text.insert(END, "\n" + separator + "\n")              
    bill_text.insert(END, f"TOTAL:{' ' * (len(header_line) - len(total_formatted))}  {total_formatted}\n")     
    bill_text.insert(END, separator)

    bill_text.config(state="disabled")                          

    Button(                                                     
        frame,
        text="Print",
        width=4,
        height=1,
        font=('Calibri', 16),
        cursor='hand2',
        fg="black",
        bg="#CCCCCC",
        bd=1,
        command=lambda: print_invoice(bill_text.get(0.0, END), invoice_id)      
    ).place(x=170, y=295)                                       


def print_invoice(text, invoice_id):
    try:                                                        
        file = open(f"{invoice_id}.txt", "x")                   
        file.write(text)                                        
        messagebox.showinfo("Print Successful!", f"Invoice was saved to {invoice_id}.txt")  
    except FileExistsError as e:
        print("Error printing invoice: ", e)                    
        messagebox.showerror("Print Error!", "File already exists.")    