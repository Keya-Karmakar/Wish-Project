import tkinter
from tkinter import  *
from tkinter import messagebox

import BrothersDay_Animation
def image():
    image_window=Toplevel()
    image_window.title("Brother & Sister")
    image_window.geometry("800x500")
    image_window.config(bg="light green")
    img=PhotoImage(file="brosis.png")
    img=img.subsample(2,4)
    label=Label(image_window,image=img,bg="white")
    label.image=img
    label.pack(pady=20)
    text=Label(image_window,text="Best Brother And Sister Forever ✨✨✨",font=("forte",25,"bold"),bg="white",fg="purple")
    text.pack()
def surprise():
    name=entry.get()
    if name=="":
        messagebox.showwarning("Warning","Enter Your Brothers Name !")
    else:
        messagebox.showinfo("Happy Brother's Day",f"Happy Brother's Day My {name} 🎁")
        image()
r=Tk()
r.title("🎁✨Brother's Day Special App✨🎁")
r.geometry("800x600")
r.config(bg="light green")
title=Label(r,text="✨Brother's Day Surprise✨",font=("ALGERIAN",25,"bold","italic"),bg="light green",fg="darkblue")
title.pack(pady=20)
n=Label(r,text="Enter Your Brother's Name",font=("forte",25,"bold","italic"),bg="light green",fg="maroon")
n.pack(pady=20)
entry=Entry(r,font=("cooper black",20,"bold"),width=20)
entry.pack(pady=10)
b=Button(r,text="Click For Surprise 🎁",font=("elephant",30,"italic"),bg="light pink",command=surprise)
b.pack(pady=20)
n=Label(r,text="🎉 Happy Brother's Day All Brothers 🎉",font=("forte",25,"bold","italic"),bg="light green",fg="dark blue")
n.pack(pady=10)
quote1=Label(r,text="Build By Miss. Keya With Lots Of Spreadlove ❤️",font=("forte",25,"bold","italic"),bg="light green",fg="dark red")
quote1.pack(side=BOTTOM,pady=20)
quote=Label(r,text="\"Brother's Are Real Friend Forever \"",font=("cooper black",25,"bold","italic"),bg="light green",fg="purple")
quote.pack(side=BOTTOM,pady=20)
r.mainloop()
