from pathlib import Path
import os
import tkinter as tk
from tkinter import messagebox, simpledialog

root = tk.Tk()
root.title("File Management System")
root.geometry("500x500")


# ---------------- FUNCTIONS ---------------- #

def create_file():
    file_name = simpledialog.askstring("Input", "Enter file name:")
    content = simpledialog.askstring("Input", "Enter file content:")

    p = Path(file_name)

    if p.exists():
        messagebox.showwarning("Warning", "FILE ALREADY EXISTS!")
    else:
        with open(file_name, 'w') as file:
            file.write(content)

        messagebox.showinfo("Success", "FILE CREATED!")


def read_file():
    file_name = simpledialog.askstring("Input", "Enter file name:")

    p = Path(file_name)

    if p.exists():
        with open(file_name, 'r') as file:
            content = file.read()

        text.delete(1.0, tk.END)
        text.insert(tk.END, content)

    else:
        messagebox.showerror("Error", "FILE NOT FOUND!")


def update_file():
    file_name = simpledialog.askstring("Input", "Enter file name:")
    content = simpledialog.askstring("Input", "Enter new content:")

    p = Path(file_name)

    if p.exists():
        with open(file_name, 'w') as file:
            file.write(content)

        messagebox.showinfo("Success", "FILE UPDATED!")

    else:
        messagebox.showerror("Error", "FILE NOT FOUND!")


def delete_file():
    file_name = simpledialog.askstring("Input", "Enter file name:")

    p = Path(file_name)

    if p.exists():
        os.remove(p)

        messagebox.showinfo("Success", "FILE DELETED!")

    else:
        messagebox.showerror("Error", "FILE NOT FOUND!")


def create_folder():
    folder_name = simpledialog.askstring("Input", "Enter folder name:")

    p = Path(folder_name)

    if p.exists():
        messagebox.showwarning("Warning", "FOLDER ALREADY EXISTS!")

    else:
        p.mkdir()

        messagebox.showinfo("Success", "FOLDER CREATED!")


def delete_folder():
    folder_name = simpledialog.askstring("Input", "Enter folder name:")

    p = Path(folder_name)

    if p.exists():
        p.rmdir()

        messagebox.showinfo("Success", "FOLDER DELETED!")

    else:
        messagebox.showerror("Error", "FOLDER NOT FOUND!")


# ---------------- BUTTONS ---------------- #

tk.Button(root, text="Create File", width=25, command=create_file).pack(pady=10)

tk.Button(root, text="Read File", width=25, command=read_file).pack(pady=10)

tk.Button(root, text="Update File", width=25, command=update_file).pack(pady=10)

tk.Button(root, text="Delete File", width=25, command=delete_file).pack(pady=10)

tk.Button(root, text="Create Folder", width=25, command=create_folder).pack(pady=10)

tk.Button(root, text="Delete Folder", width=25, command=delete_folder).pack(pady=10)

# Text Area
text = tk.Text(root, height=10, width=50)
text.pack(pady=20)

root.mainloop()