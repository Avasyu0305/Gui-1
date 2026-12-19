#import necessary libraries
'''from tkinter import *

#Create Window
window = Tk()

# Set window title and Geometry
window.title('My First GUI Application')
window.geometry('400x300')

#Start the GUI event loop
window.mainloop()'''

from tkinter import *
from datetime import date

root = Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")

lbl = Label(text="Hey There!", fg="white", bg="black", font=("Arial Bold", 20), height=1,width=300)

lbl.pack()
name_lbl = Label(text="Full Name", bg="black", fg="white")
name_lbl.pack()

name_entry = Entry()
name_entry.pack()

def display():
    name = name_entry.get()
    global Message
    message = "Welcome to the Application!  today's date is:"
    greet = "hello " + name + "!"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(root, height=5, width=50)
text_box.pack()

btn = Button(text="Submit", command=display, fg="white", bg="black")
btn.pack()
root.mainloop()