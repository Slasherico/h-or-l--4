from tkinter import Tk
from tkinter import *
import tkinter.messagebox
from random import randint

def print_name():
    entered_name = name_entry.get()
    Message = (f"Entered name: {entered_name}")
    tkinter.messagebox.showinfo(title= "Welcome!", message = Message)
    frame_1.place_forget()
    frame_2.place(x = 0, y = 75)

window = Tk()
window.title("Higher or Lower")
window.geometry("450x450")

num_gen = randint(1, 100)

clr = "Black"
attpm = 6

def numcomp():
    global attpm
    attpm -= 1
    att.config(text=str(attpm))
    usr_answr = int(guess_entry.get())
    guess_entry.delete(0, END)
    if usr_answr == num_gen:
        deter.config(text = f"You got it the number was {num_gen}")
    elif usr_answr > num_gen:
        deter.config(text = "Your number is to High")
    else:
        deter.config(text = "Your number is too Low")
        

frame_1 = Frame(window, width= 450, height= 450)
frame_1.place(x = 20, y = 20)

Title = Label(window, text = "Higher or lower", font = ("Aptos", 25, "bold"), fg = "White", bg = "Cyan")
Title.place(x = 135, y = 25)

name_label = Label(frame_1, text="Enter your name: ")
name_label.place(x=25, y=100)

name_entry = Entry(frame_1)
name_entry.place(x=145, y=100)

enter_button = Button(frame_1, text="Enter", fg= "Cyan", command = print_name)
enter_button.place(x=350, y=95)

frame_2 = Frame(window, width = 450, height = 450)
# frame_2.place( x = 0, y = 75)

guess_label = Label(frame_2, text="My Guess:")
guess_label.place(x=25, y=100)

guess_entry = Entry(frame_2)
guess_entry.place(x=145, y=100)

ent_button = Button(frame_2, text="Enter", fg= "Red", command = numcomp)
ent_button.place(x=350, y=95)

deter = Label(window,fg = clr)
deter.place(x = 25, y = 250)

att = Label(window, text = attpm,fg = "Purple")
att.place(x = 325, y = 250)


window.mainloop()