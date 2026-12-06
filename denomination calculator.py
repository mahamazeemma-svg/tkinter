from tkinter import *
from tkinter import messagebox 
from PIL import Image, ImageTk 

root = Tk()
root.title("Denomination Calculator")
root.configure(bg = "light blue")
root.geometry("650x400")
upload = Image.open("image.jpg")
upload = upload.resize((300,300))
image = ImageTk.PhotoImage(upload)

label = Label(root , image = image , bg = "light blue")
label.place(x =180, y = 20)
label2 = Label(root , text = "hey user welcome to denomination calculator" , bg = "light blue")
label2.place(relx = 0.5 , y = 340 , anchor = CENTER)

