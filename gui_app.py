# gui_app.py

import tkinter as tk
from tkinter import messagebox
import psycopg2

from business_layer import In450Business


class In450App:
    def __init__(self, root):
        self.root = root
        self.root.title("IN450 Unit 3 Data Access App")

        self.biz = None

        self.build_login_frame()

        self.main_frame = None

    # LOGIN SCREEN
    def build_login_frame(self):
        """Create the login form for server, database, user, password."""
        self.login_frame = tk.Frame(self.root)
        self.login_frame.pack(padx=10, pady=10)

        # Server
        tk.Label(self.login_frame, text="Server:").grid(row=0, column=0, sticky="e")
        self.entry_server = tk.Entry(self.login_frame)
        self.entry_server.grid(row=0, column=1)
        self.entry_server.insert(0, "localhost")  # default for Postgres.app

        # Database
        tk.Label(self.login_frame, text="Database:").grid(row=1, column=0, sticky="e")
        self.entry_database = tk.Entry(self.login_frame)
        self.entry_database.grid(row=1, column=1)
        self.entry_database.insert(0, "postgres")  # assignment uses postgres DB

        # User
        tk.Label(self.login_frame, text="User:").grid(row=2, column=0, sticky="e")
        self.entry_user = tk.Entry(self.login_frame)
        self.entry_user.grid(row=2, column=1)

        # Password
        tk.Label(self.login_frame, text="Password:").grid(row=3, column=0, sticky="e")
        self.entry_password = tk.Entry(self.login_frame, show="*")
        self.entry_password.grid(row=3, column=1)

        # Login button
        btn_login = tk.Button(self.login_frame, text="Login", command=self.handle_login)
        btn_login.grid(row=4, column=0, columnspan=2, pady=10)

    def handle_login(self):
        """Read login fields, try to connect, and either show error or main UI."""
        server = self.entry_server.get().strip()
        database = self.entry_database.get().strip()
        user = self.entry_user.get().strip()
        password = self.entry_password.get().strip()

        if not server or not database or not user:
            messagebox.showerror("Login Error", "Please fill in all fields.")
            return

        try:
            self.biz = In450Business(server, database, user, password)
        except psycopg2.OperationalError as e:
            messagebox.showerror("Login Error", f"Could not connect to database:\n{e}")
            self.biz = None
            return
        except Exception as e:
            messagebox.showerror("Login Error", f"Unexpected error:\n{e}")
            self.biz = None
            return

        messagebox.showinfo("Login Successful", f"Logged in as {user}")

        self.login_frame.destroy()
        self.build_main_frame()

    # MAIN APP SCREEN
    def build_main_frame(self):
        """Create main app buttons and text area after a successful login."""
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(padx=10, pady=10)

        # Frame for buttons
        button_frame = tk.Frame(self.main_frame)
        button_frame.pack(pady=10)

        # Buttons that call business layer queries
        btn_count_a = tk.Button(button_frame, text="Count IN450a rows", command=self.show_in450a_count)
        btn_names_b = tk.Button(button_frame, text="Show IN450b names", command=self.show_in450b_names)
        btn_count_c = tk.Button(button_frame, text="Count IN450c rows", command=self.show_in450c_count)
        btn_show_b = tk.Button(button_frame, text="Show IN450b data", command=self.show_in450b_data)

        btn_count_a.grid(row=0, column=0, padx=5, pady=5)
        btn_names_b.grid(row=0, column=1, padx=5, pady=5)
        btn_count_c.grid(row=0, column=2, padx=5, pady=5)
        btn_show_b.grid(row=0, column=3, padx=5, pady=5)

        # Text box for showing results
        self.text = tk.Text(self.main_frame, width=100, height=20)
        self.text.pack(padx=10, pady=10)

        # Ensure DB connection closes when window closes
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def clear_text(self):
        self.text.delete("1.0", tk.END)

    # BUTTON HANDLERS
    def show_in450a_count(self):
        """Call business layer to get IN450a row count."""
        try:
            count = self.biz.get_in450a_row_count()
            messagebox.showinfo("IN450a Row Count", f"Number of rows in IN450a: {count}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not get IN450a row count:\n{e}")

    def show_in450b_names(self):
        """Call business layer to get list of first/last names from IN450b."""
        self.clear_text()
        try:
            rows = self.biz.get_in450b_names()
            for first, last in rows:
                self.text.insert(tk.END, f"{first} {last}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Could not get IN450b names:\n{e}")

    def show_in450c_count(self):
        """Call business layer to get IN450c row count."""
        try:
            count = self.biz.get_in450c_row_count()
            messagebox.showinfo("IN450c Row Count", f"Number of rows in IN450c: {count}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not get IN450c row count:\n{e}")

    def show_in450b_data(self):
        self.clear_text()
        try:
            rows = self.biz.get_in450b_all()
            for row in rows:
                self.text.insert(tk.END, f"{row}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Could not get IN450b data:\n{e}")

    # CLEANUP
    def on_close(self):
        """Close DB connection and window on exit."""
        if self.biz:
            self.biz.close()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = In450App(root)
    root.mainloop()