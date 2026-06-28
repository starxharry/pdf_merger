import tkinter as tk # for ui such as buttons theme etc
from tkinter import filedialog as fld# 2nd module I added to open windows file picker
from tkinter import messagebox as mb # To create a pop up msg
from pypdf import   PdfReader, PdfWriter 
import os
#  ==================================================
# Adding memory for id
#  ==================================================

pdf_list=[]




#  ==================================================
# Here will be all functions 
#  ==================================================
def add_pdf():
    # ask open will ask us to open a file but it will show everyfile and anything can be selected
    # To solve this I stored *.pdf in filetype so it will only select pdf files
    file_path = fld.askopenfilename(filetypes=[("PDF File", "*.pdf")])
    # Also I put a condition so if a pdf file gets selected it will tell me
    if file_path:
        pdf_list.append(file_path)
        print(f"File : {file_path} successfully added ")
        print(f"Total pdf files: {len(pdf_list)}")
        clean_name=os.path.basename(file_path)
        listbox.insert(tk.END,clean_name)

def del_pdf():
    # To see which files user selected
    selected_files = listbox.curselection()
    # If no file selected and user tries to delete something
    if not selected_files:
        mb.showwarning("Oops please select a file to delete")
        return
    
    
    # curselection gives us a tuple like (0,) so we grab the first number
    index = selected_files[0]
    
    # Now to delete it from front
    listbox.delete(index)
    
    # To delete from memory 
    
    pdf_list.pop(index)
def merge_pdfs():    
    # Safety check first to see if there are more than one pdf files
    if len(pdf_list)<2:
        mb.showwarning("Please add more than one pdf")   
        return
    # Ask user where he wants to save file
    save_path = fld.asksaveasfilename(defaultextension=".pdf",filetypes=[("PDF", "*.pdf")])
    if not save_path:
        return # User didn't save
    
    # Now my original logic 
    
    writer = PdfWriter()
    for file in pdf_list:
        reader = PdfReader(file)
        for page in reader.pages:
            writer.add_page(page)
            
    # Now to save file
    with open(save_path, "wb") as f:
        writer.write(f)
    mb.showinfo("Success ! Pdfs have been merged")
    pdf_list.clear()
#  ==================================================
# Here will be the Ui
#  ==================================================


# First of all I will create a blank page

root = tk.Tk()

root.title("Starx pdf tool") # It will give it a title

# Now let's set the size for the window

root.geometry("720x440")

# To sset colour for it 

root.configure(bg="Lightblue")

# Very imp thing is to add root.mainloop() at the end of Tkinter code block

#  ==================================================
# Here I will create buttons
#  ==================================================

# to add buttons : add_btn = tk.Button()

# Now i will create a button, attach it to root and give it text and a  command

# Add pdf button
add_btn = tk.Button(root, text="➕ Add a pdf", command = add_pdf, font=("Arial",14), bg="White")
add_btn.pack(pady=20)

# Delete button
del_btn= tk.Button(root, text="Delete a Pdf", command = del_pdf, font=("Arial", 14),bg ="White")
del_btn.pack(pady=30)

# Merge button
merge_btn = tk.Button(root, text = " Merge pdf",command = merge_pdfs,font = ("Arial", 14), bg="White", fg="Green") 
merge_btn.pack(pady=10)
# pack will tell tkinter to draw the button and pady will push button down 50 pixels to make it not look merged

listbox = tk.Listbox(root, width=60, height=10, font=("Arial", 12))
listbox.pack(pady=40)

root.mainloop()