import tkinter as tk
from tkinter import messagebox
import sqlite3
import subprocess

DB_NAME = "shoplaza.db"


class Dashboard:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Shoplaza Admin Dashboard")

        self.root.geometry("1000x650")

        self.root.configure(bg="#f4f6f9")

        self.create_widgets()

        self.load_stats()

        self.root.mainloop()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    # ----------------------
    # UI
    # ----------------------

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="🧻 SHOPLAZA ADMIN DASHBOARD",
            font=("Arial", 22, "bold"),
            bg="#0d6efd",
            fg="white",
            pady=15
        )

        title.pack(fill=tk.X)

        # Stats Frame

        stats_frame = tk.Frame(
            self.root,
            bg="#f4f6f9"
        )

        stats_frame.pack(
            pady=20
        )

        self.products_label = tk.Label(
            stats_frame,
            text="Products: 0",
            font=("Arial", 14, "bold"),
            width=20,
            bg="white"
        )

        self.products_label.grid(
            row=0,
            column=0,
            padx=10
        )

        self.orders_label = tk.Label(
            stats_frame,
            text="Orders: 0",
            font=("Arial", 14, "bold"),
            width=20,
            bg="white"
        )

        self.orders_label.grid(
            row=0,
            column=1,
            padx=10
        )

        self.users_label = tk.Label(
            stats_frame,
            text="Users: 0",
            font=("Arial", 14, "bold"),
            width=20,
            bg="white"
        )

        self.users_label.grid(
            row=0,
            column=2,
            padx=10
        )

        # Menu Buttons

        btn_frame = tk.Frame(
            self.root,
            bg="#f4f6f9"
        )

        btn_frame.pack(
            pady=30
        )

        tk.Button(
            btn_frame,
            text="🛒 Product Manager",
            width=25,
            height=3,
            bg="#198754",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.open_products
        ).grid(
            row=0,
            column=0,
            padx=20,
            pady=20
        )

        tk.Button(
            btn_frame,
            text="📦 Order Manager",
            width=25,
            height=3,
            bg="#fd7e14",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.open_orders
        ).grid(
            row=0,
            column=1,
            padx=20,
            pady=20
        )

        tk.Button(
            btn_frame,
            text="🤖 Chatbot",
            width=25,
            height=3,
            bg="#0dcaf0",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.open_chatbot
        ).grid(
            row=1,
            column=0,
            padx=20,
            pady=20
        )

        tk.Button(
            btn_frame,
            text="🔄 Refresh",
            width=25,
            height=3,
            bg="#6c757d",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.load_stats
        ).grid(
            row=1,
            column=1,
            padx=20,
            pady=20
        )

        # Footer

        footer = tk.Label(
            self.root,
            text="Shoplaza Tissue Paper Export Management System",
            font=("Arial", 10),
            bg="#f4f6f9"
        )

        footer.pack(
            side=tk.BOTTOM,
            pady=10
        )

    # ----------------------
    # Load Statistics
    # ----------------------

    def load_stats(self):

        conn = self.get_connection()

        cur = conn.cursor()

        cur.execute(
            "SELECT COUNT(*) FROM products"
        )

        products = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM orders"
        )

        orders = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM users"
        )

        users = cur.fetchone()[0]

        conn.close()

        self.products_label.config(
            text=f"Products: {products}"
        )

        self.orders_label.config(
            text=f"Orders: {orders}"
        )

        self.users_label.config(
            text=f"Users: {users}"
        )

    # ----------------------
    # Open Modules
    # ----------------------

    def open_products(self):

        try:
            subprocess.Popen(
                ["python", "products.py"]
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e)
            )

    def open_orders(self):

        try:
            subprocess.Popen(
                ["python", "orders.py"]
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e)
            )

    def open_chatbot(self):

        try:
            subprocess.Popen(
                ["python", "main.py"]
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e)
            )


if __name__ == "__main__":
    Dashboard()