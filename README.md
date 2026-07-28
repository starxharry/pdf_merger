PDF merger :

" A light weight tool which can be used to easily merge pdf files without even needing an internet connection " 

# Core Features :
. Local file processing : It uses 'pypdf' library to read and write pdf files without an internet connection, keeping 
  documents completely private

. GUI :I have built a simple working interface from scratch using 'tkinter' library.

. Memory managment : I wrote logic to maintain a dynamic memory array (`pdf_list`) of selected PDFs in the background.
  This allows users to safely add or remove files from the UI before committing to a final merge.

. Error Handling and UX : Integrated file pickers that filter strictly for `.pdf` extensions and added pop-upwarnings (via `messagebox`). 
  The app won't crash if someone tries to merge a single file or forgets to select a file before clicking delete.

# What I learned :
Building this tool taught me how desktop applications manage data locally. I learned how to make a graphical user interface (GUI)
work with background logic, handle lists so items don't get out of sync and catch user mistakes (like trying to merge just one file)
before they break the program.

# Tech stack :
1. Language : Python (3.10)
2. Libraries : Pypdf, os and tkinter

# How to Run It Locally

1. Clone the repo:
   ```bash
   git clone [https://github.com/yourusername/starx-pdf-tool.git](https://github.com/yourusername/starx-pdf-tool.git)
   cd starx-pdf-tool

2. Install the required libraries :
   pip install tkinter
   pip install pypdf

3. Run the application :
   python main.py
