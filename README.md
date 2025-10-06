import os

def generate_readme_content():
    """
    Generates the content for the README.md file as a multiline string.
    """
    readme_text = """# Customer Information Management App

A simple desktop application built with **Tkinter** for managing and storing customer contact information in a local **SQLite** database.

## Features

* **Graphical User Interface (GUI):** A user-friendly form created with Tkinter.
* **Local Database Storage:** Persists customer data in an `customer_info.db` SQLite file.
* **Data Validation:** Requires **Name** and **Email** fields.
* **Email Format Check:** Uses regular expressions (`re`) to validate email structure.
* **Form Clearing:** Automatically clears the input fields upon successful submission.
* **Preferred Contact:** A dropdown menu allows users to select their preferred contact method.

## Getting Started

### Prerequisites

You only need **Python 3** installed on your system. This application uses standard libraries, so no additional package installation is required.

### Installation & Setup

1.  **Save the Code:** Save the provided Python code into a file named, for example, `customer_app.py`.
2.  **Run the Application:** Open your terminal or command prompt, navigate to the directory where you saved the file, and run:

    ```bash
    python customer_app.py
    ```

The application window will open automatically.

### Database Initialization

The first time you run the application and successfully submit a form, the `customer_info.db` file will be **automatically created** in the same directory. The application creates a table named `customers` with the following schema:

| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY` | Unique ID for the customer. |
| `name` | `TEXT` | `NOT NULL` | Full name of the customer. |
| `birthday` | `TEXT` | | Birthday (e.g., YYYY-MM-DD). |
| `email` | `TEXT` | `NOT NULL` | Customer's email address. |
| `phone` | `TEXT` | | Phone number. |
| `address` | `TEXT` | | Street address. |
| `preferred_contact` | `TEXT` | | Method chosen from the dropdown. |

## Usage

1.  **Open the App:** Run the script as shown in the Installation section.
2.  **Enter Information:** Fill out the required fields (**Name** and **Email**) and any other optional data.
3.  **Select Contact:** Choose the customer's **Preferred Contact** method from the dropdown (Email, Phone, or Mail).
4.  **Submit:** Click the **"Submit Information"** button.
    * If successful, a confirmation message will appear, and the form will clear.
    * If validation fails (missing Name/Email or invalid email format), an error message will pop up.
5.  **View Data:** To view the stored data, you can use any SQLite browser tool to open the generated `customer_info.db` file.

## Code Structure

The code is organized into three main sections:

### 1. Database Interaction Function (`submit_data`)

* Handles all steps after the user clicks "Submit."
* Performs mandatory field checks and email format validation using `re`.
* Connects to `customer_info.db` and executes the `INSERT` query.
* Shows success/error messages and clears the form fields.

### 2. GUI Setup (`create_gui`)

* Initializes the main Tkinter window and applies a modern `clam` theme.
* Defines `tk.StringVar` objects to manage all the form data.
* Uses `ttk.Frame`, `ttk.Label`, `ttk.Entry`, and `ttk.Combobox` to build the layout using the `grid` geometry manager.
* Sets up the **Submit Button** and links it to the `submit_data` function using a `lambda` to pass the collected data.

### 3. Application Entry Point (`if __name__ == "__main__":`)

* A standard Python entry point that simply calls the `create_gui()` function to start the application.

## Development Notes

### Future Enhancements

* Add a **Search/View Data** functionality to display existing customer records.
* Implement **Update** and **Delete** functionality for data maintenance.
* Add more rigorous validation (e.g., date format for Birthday, phone number format).
* Create the database table *before* the first submission to make the initial setup more explicit.

## License

This project is open-source. Since no specific license was provided, it is assumed to be **Unlicensed** for personal use.
"""
    return readme_text

def create_readme_file(filename="README.md"):
    """
    Writes the generated README content to a file.
    """
    content = generate_readme_content()
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Successfully created {filename} in the current directory.")
        print("-" * 30)
        print(content[:300] + "...") # Print a snippet
    except IOError as e:
        print(f"Error writing file {filename}: {e}")

# --- Execution ---
if __name__ == "__main__":
    # To print the README content to the console:
    # print(generate_readme_content())
    
    # To create and save the README.md file:
    create_readme_file()
