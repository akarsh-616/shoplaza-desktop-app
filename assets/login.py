import tkinter as tk
from tkinter import messagebox
import subprocess


class LoginSystem:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Shoplaza Login")

        self.root.geometry("500x400")

        self.root.configure(bg="#f4f6f9")

        self.create_widgets()

        self.root.mainloop()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="🧻 SHOPLAZA",
            font=("Arial", 24, "bold"),
            bg="#f4f6f9",
            fg="#0d6efd"
        )

        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Tissue Paper Export Management",
            font=("Arial", 12),
            bg="#f4f6f9"
        )

        subtitle.pack()

        login_frame = tk.Frame(
            self.root,
            bg="white",
            padx=20,
            pady=20
        )

        login_frame.pack(
            pady=30
        )

        tk.Label(
            login_frame,
            text="Username",
            bg="white"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )

        self.username_entry = tk.Entry(
            login_frame,
            width=30
        )

        self.username_entry.grid(
            row=1,
            column=0,
            pady=5
        )

        tk.Label(
            login_frame,
            text="Password",
            bg="white"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            pady=5
        )

        self.password_entry = tk.Entry(
            login_frame,
            show="*",
            width=30
        )

        self.password_entry.grid(
            row=3,
            column=0,
            pady=5
        )

        login_btn = tk.Button(
            login_frame,
            text="Login",
            bg="#198754",
            fg="white",
            width=20,
            font=("Arial", 11, "bold"),
            command=self.login
        )

        login_btn.grid(
            row=4,
            column=0,
            pady=20
        )

        demo = tk.Label(
            self.root,
            text="Demo Login\nUsername: admin\nPassword: admin123",
            bg="#f4f6f9",
            fg="gray"
        )

        demo.pack()

    def login(self):

        username = self.username_entry.get().strip()

        password = self.password_entry.get().strip()

        if (
            username == "admin"
            and
            password == "admin123"
        ):

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            self.root.destroy()

            subprocess.Popen(
                ["python", "dashboard.py"]
            )

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )


if __name__ == "__main__":
    LoginSystem()