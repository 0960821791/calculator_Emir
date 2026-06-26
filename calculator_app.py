from tkinter import *
def ab():
    global h,i
    j.delete(0,END)
    j.insert(0, float(h.get()) + float(i.get()))
def ac():
    global h,i
    j.delete(0,END)
    j.insert(0,float(h.get())-float(i.get()))
def ad():
    global h,i
    j.delete(0,END)
    j.insert(0,float(h.get())*float(i.get()))
def ae():
    global h,i
    j.delete(0,END)
    j.insert(0,float(h.get())/(float(i.get())))
def af():
    global h,i
    j.delete(0,END)
    j.insert(0,float(h.get())**float(i.get()))
r=Tk()
r.title("calculator")
r.geometry("300x100")
b=Button(r,text="+",width=5,height=3,font=8,command=ab)
c=Button(r,text="-",width=5,height=3,font=8,command=ac)
d=Button(r,text="*",width=5,height=3,font=8,command=ad)
e=Button(r,text="/",width=5,height=3,font=8,command=ae)
f=Button(r,text="^",width=5,height=3,font=8,command=af)
g=Label(r,text="enter the numbers",font=7)
h=Entry(r,width=10,font=10)
i=Entry(r,width=10,font=10)
j=Entry(r,width=10,font=10)
g.grid(row=0,column=0)
h.grid(row=0,column=1)
i.grid(row=1,column=1)
b.grid(row=2,column=0)
c.grid(row=2,column=1)
d.grid(row=2,column=2)
e.grid(row=2,column=3)
f.grid(row=2,column=4)
j.grid(row=3,column=1)
r.mainloop()

