import tkinter as tk
from tkinter import messagebox
import random

def password(event=None):

    length=entry.get()
    if not length.strip().isdigit():
        messagebox.showerror("Invalid Length","Please enter a valid length in number")
        return
    
    Passh = "".join(random.sample("1234567890qwertyuiopasdfghjklzxcvbnm<>?/!@#$%^&*()QWERTYUIOPASDFGHJKLZXCVBNM", int(length)))
    if not length.strip().isdigit():
        messagebox.showerror("Invalid input","Please enter a valid length for your password ")
        return
    else:
        result_label.config(text=f"{Passh}",fg='Black')



def copy():
    tc= result_label.cget("text")
    root.clipboard_clear()
    root.clipboard_append(tc)
    messagebox.showinfo("Copied ","Text copied to clipboard")



def refresh():
    entry.delete(0, tk.END)
    result_label.config(text="")



root=tk.Tk()
root.title("Password Generator")
root.configure(bg="skyblue")
root.geometry("500x320")
root.resizable(False,False)


label=tk.Label(root,text="Enter the length for your Password :",font=('Arial',18),bg='skyblue')
label.pack(pady=10)

entry= tk.Entry(root, font=('Arial',12),justify='center',borderwidth=(5),bg='lightblue')
entry.pack(pady=5)
entry.focus_set()

check_button= tk.Button(root,text="Generate",command=password,font=('Arial',12),bg='lightblue')
check_button.pack(pady=10)

result_label=tk.Label(root,text="",font=('Arial',14),bg='skyblue',borderwidth=5,relief="ridge",padx=100,pady=5)
result_label.pack(padx=10,pady=10)

copy_button = tk.Button(root, text='Copy',command=copy,font=('Arial',12),bg='lightblue')
copy_button.pack(pady=10)

refresh_button=tk.Button(root, text='Refresh',command=refresh,font=('Arial',12),bg='lightblue')
refresh_button.pack(pady=10)

root.bind("<Return>",password)

root.mainloop()
