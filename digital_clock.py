from tkinter import *
from time import *

window=Tk()
window.config(background="steelblue1")
window.title("Digital Clock")

def show_time():
    string=strftime('%H:%M:%S %p')
    time_lbl.config(text=string)
    time_lbl.after(1000,time)

time_lbl=Label(window,font=("Calibri",40,"bold"),bg="orange",fg="white")
time_lbl.pack(anchor="center")

show_time()
window.mainloop()





