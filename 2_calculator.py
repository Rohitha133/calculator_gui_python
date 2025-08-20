import tkinter as tk
from tkinter import ttk

root=tk.Tk()
root.title("Calculator")
root.geometry("600x500")

val1=tk.StringVar()
val2=tk.StringVar()
result=tk.StringVar()
def add():
    try:
        res=float(val1.get())+float(val2.get())
    except:
        result.set(f"Values should be in integer or float")
    else:
        result.set(f"Result={res}")
def sub():
    try:
        res=float(val1.get())-float(val2.get())
    except:
        result.set(f"Values should be in integer or float")
    else:
        result.set(f"Result={res}")

def mul():
    try:
        res = float(val1.get()) * float(val2.get())
    except:
        result.set(f"Values should be in integer or float")
    else:
        result.set(f"Result={res}")

def div():
    try:
        res=float(val1.get())/float(val2.get())
    except ZeroDivisionError:
        result.set("Denominator should not be zero")
    except:
        result.set(f"Values should be in integer or float")
    else:
        result.set(f"Result={res}")

tk.Label(root,text="Enter value A: ").grid(row=0,column=0)
tk.Entry(root,textvariable=val1).grid(row=0,column=1)
tk.Label(root,text="Enter value B: ").grid(row=1,column=0)
tk.Entry(root,textvariable=val2).grid(row=1,column=1)

# 4 buttons
tk.Button(root,text="Addition",command=add).grid(row=2,column=0)
tk.Button(root,text="Subtraction",command=sub).grid(row=2,column=1)
tk.Button(root,text="Multiplication",command=mul).grid(row=3,column=0)
tk.Button(root,text="Division",command=div).grid(row=3,column=1)

tk.Label(root,textvariable=result).grid(row=4,column=0)

root.mainloop()