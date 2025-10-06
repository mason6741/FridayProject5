import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import re # For email validation

# --- Database Interaction Function ---

def submit_data(name, birthday, email, phone, address, preferred_contact, form_entries):
    """
    Handles data validation, insertion into the database, and form clearing.
    form_entries is a list of Tkinter Entry widgets to clear.
    """
    # 1. Basic Data Validation (Requirement: Name and Email are NOT NULL in DB)
    if not name or not email:
        messagebox.showerror("Validation Error", "Name and Email are required fields.")
        return

    # 2. Advanced Validation (Email Format)
    # A simple regex for basic email format check
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.fullmatch(email_regex, email):
        messagebox.showerror("Validation Error", "Invalid email format.")
        return

    try:
        # 3. Insert Data into Database
        conn = sqlite3.connect('customer_info.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO customers (name, birthday, email, phone, address, preferred_contact) VALUES (?, ?, ?, ?, ?, ?)",
            (name, birthday, email, phone, address, preferred_contact)
        )

        conn.commit()
        conn.close()

        # 4. Success Message and Form Clearing
        messagebox.showinfo("Success", "Customer information submitted successfully!")

        # Clear the form fields (Requirement)
        for entry in form_entries:
            # Check if it's a standard Entry widget
            if isinstance(entry, tk.Entry):
                entry.delete(0, tk.END)
            # Check if it's the Combobox/Dropdown for preferred contact
            elif isinstance(entry, tk.StringVar):
                entry.set("Email") # Reset dropdown to default
                
    except Exception as e:
        messagebox.showerror("Database Error", f"An error occurred: {e}")


# --- GUI Setup ---

def create_gui():
    """Sets up the main Tkinter window and widgets."""
    root = tk.Tk()
    root.title("Customer Information Management")
    root.geometry("450x350")

    # Use a modern theme for better aesthetics
    style = ttk.Style()
    style.theme_use('clam')

    # Data variables to hold the form input
    name_var = tk.StringVar()
    birthday_var = tk.StringVar()
    email_var = tk.StringVar()
    phone_var = tk.StringVar()
    address_var = tk.StringVar()
    # Variable for the dropdown menu
    contact_var = tk.StringVar(value="Email") # Set initial value

    # Frame to hold all widgets with some padding
    main_frame = ttk.Frame(root, padding="10 10 10 10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    root.grid_columnconfigure(0, weight=1)
    root.grid_rowconfigure(0, weight=1)

    # --- Widget Creation and Layout ---

    fields = [
        ("Name (Required):", name_var),
        ("Birthday (YYYY-MM-DD):", birthday_var),
        ("Email (Required):", email_var),
        ("Phone Number:", phone_var),
        ("Address:", address_var),
    ]

    form_entries = []
    row_num = 0
    for label_text, text_var in fields:
        # Label
        label = ttk.Label(main_frame, text=label_text)
        label.grid(row=row_num, column=0, sticky=tk.W, pady=2, padx=5)

        # Entry Field
        entry = ttk.Entry(main_frame, width=40, textvariable=text_var)
        entry.grid(row=row_num, column=1, sticky=(tk.W, tk.E), pady=2, padx=5)
        form_entries.append(entry)
        row_num += 1

    # Preferred Contact Method (Dropdown/Combobox)
    contact_label = ttk.Label(main_frame, text="Preferred Contact:")
    contact_label.grid(row=row_num, column=0, sticky=tk.W, pady=2, padx=5)

    contact_options = ["Email", "Phone", "Mail"]
    contact_menu = ttk.Combobox(main_frame, textvariable=contact_var, values=contact_options, state='readonly', width=38)
    contact_menu.grid(row=row_num, column=1, sticky=(tk.W, tk.E), pady=2, padx=5)
    form_entries.append(contact_var) # Add the variable for clearing
    row_num += 1

    # --- Submit Button ---

    submit_button = ttk.Button(
        main_frame,
        text="Submit Information",
        command=lambda: submit_data(
            name_var.get(),
            birthday_var.get(),
            email_var.get(),
            phone_var.get(),
            address_var.get(),
            contact_var.get(),
            form_entries # Pass the list of entry widgets for clearing
        )
    )
    submit_button.grid(row=row_num, column=0, columnspan=2, pady=10)


    # Configure column weights so input fields expand
    main_frame.grid_columnconfigure(1, weight=1)

    root.mainloop()

# --- Run the Application ---
if __name__ == "__main__":
    create_gui()


    