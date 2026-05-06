from tkinter import *
from time import strftime

root = Tk()
root.title('Clock')
root.resizable(0,0)

def time():
    string = strftime('%H:%M:%S %p')
    lbl.config(text = string)
    lbl.after(1000, time)


lbl = Label(root, font = ('RoclinePersonalUseOnly-Regular.ttf', 90), background = 'DarkBlue', foreground = 'white')

lbl.pack( anchor = 'center')
time()

mainloop()