from tkinter import *

root = Tk()
root.title("Top of Window")
root.geometry("400x300")

def topwin():
    top = Toplevel()
    top.title("New Window")
    top.geometry("100x180")

    l2 = Label(top, text="This is a new window")
    l2.pack()

    top.mainloop()

label = Label(root, text="This is the main window")
label.pack()

btn = Button(root, text="Open New Window", command=topwin)
btn.pack()

root.mainloop()
