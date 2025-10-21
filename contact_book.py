import tkinter as tk
from tkinter import messagebox

# Function to add a new contact
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    # Validate empty fields
    if not name or not phone or not email:
        messagebox.showerror("Error", "All fields are required!")
        return

    # Create contact string and insert into Listbox
    contact = f"{name} | {phone} | {email}"
    contact_listbox.insert(tk.END, contact)

    # Clear entry fields
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# Function to remove selected contact
def remove_contact():
    selected_indices = contact_listbox.curselection()
    if not selected_indices:
        messagebox.showerror("Error", "Please select a contact to remove.")
        return
    for index in reversed(selected_indices):  # remove from end to avoid index shifting
        contact_listbox.delete(index)

# Create main window
root = tk.Tk()
root.title("Contact Book")
root.geometry("500x400")
# root.iconbitmap("icon.ico")  # Optional: set a custom icon

# Frame for Listbox and Scrollbar
list_frame = tk.Frame(root)
list_frame.pack(pady=10)

# Scrollbar
scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)

# Listbox
contact_listbox = tk.Listbox(list_frame, width=60, yscrollcommand=scrollbar.set, selectmode=tk.MULTIPLE)
scrollbar.config(command=contact_listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
contact_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

# Frame for entry fields
entry_frame = tk.Frame(root)
entry_frame.pack(pady=10)

# Labels and entries
name_label = tk.Label(entry_frame, text="Name:")
name_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
name_entry = tk.Entry(entry_frame, width=30)
name_entry.grid(row=0, column=1, padx=5, pady=5)

phone_label = tk.Label(entry_frame, text="Phone:")
phone_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
phone_entry = tk.Entry(entry_frame, width=30)
phone_entry.grid(row=1, column=1, padx=5, pady=5)

email_label = tk.Label(entry_frame, text="Email:")
email_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
email_entry = tk.Entry(entry_frame, width=30)
email_entry.grid(row=2, column=1, padx=5, pady=5)

# Frame for buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Contact", width=15, command=add_contact, bg="lightblue")
add_button.grid(row=0, column=0, padx=5)

remove_button = tk.Button(button_frame, text="Remove Selected", width=15, command=remove_contact, bg="lightcoral")
remove_button.grid(row=0, column=1, padx=5)

# Start main loop
root.mainloop()
