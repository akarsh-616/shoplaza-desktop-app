import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

DB_NAME = "shoplaza.db"


class ProductManager:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("Shoplaza Product Manager")
        self.root.geometry("900x600")

        self.create_widgets()
        self.load_products()

        self.root.mainloop()

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="🧻 Shoplaza Product Management",
            font=("Arial", 18, "bold")
        )

        title.pack(pady=10)

        # Product Form

        form = tk.Frame(self.root)
        form.pack(pady=10)

        tk.Label(form, text="Product Name").grid(
            row=0,
            column=0,
            padx=5,
            pady=5
        )

        self.name_entry = tk.Entry(form, width=25)
        self.name_entry.grid(row=0, column=1)

        tk.Label(form, text="GSM").grid(
            row=1,
            column=0
        )

        self.gsm_entry = tk.Entry(form, width=25)
        self.gsm_entry.grid(row=1, column=1)

        tk.Label(form, text="Ply").grid(
            row=2,
            column=0
        )

        self.ply_entry = tk.Entry(form, width=25)
        self.ply_entry.grid(row=2, column=1)

        tk.Label(form, text="MOQ").grid(
            row=3,
            column=0
        )

        self.moq_entry = tk.Entry(form, width=25)
        self.moq_entry.grid(row=3, column=1)

        tk.Label(form, text="Price").grid(
            row=4,
            column=0
        )

        self.price_entry = tk.Entry(form, width=25)
        self.price_entry.grid(row=4, column=1)

        tk.Label(form, text="Stock").grid(
            row=5,
            column=0
        )

        self.stock_entry = tk.Entry(form, width=25)
        self.stock_entry.grid(row=5, column=1)

        # Buttons

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame,
            text="Add Product",
            bg="green",
            fg="white",
            command=self.add_product
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            btn_frame,
            text="Delete Product",
            bg="red",
            fg="white",
            command=self.delete_product
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            btn_frame,
            text="Refresh",
            command=self.load_products
        ).pack(side=tk.LEFT, padx=10)

        # Table

        columns = (
            "ID",
            "Name",
            "GSM",
            "Ply",
            "MOQ",
            "Price",
            "Stock"
        )

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
            )

            self.tree.column(
                col,
                width=120
            )

        self.tree.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

    def load_products(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        conn = self.get_connection()
        cur = conn.cursor()

        cur.execute("""
        SELECT *
        FROM products
        """)

        rows = cur.fetchall()

        conn.close()

        for row in rows:
            self.tree.insert(
                "",
                tk.END,
                values=row
            )

    def add_product(self):

        try:

            name = self.name_entry.get()
            gsm = int(self.gsm_entry.get())
            ply = self.ply_entry.get()
            moq = int(self.moq_entry.get())
            price = float(self.price_entry.get())
            stock = int(self.stock_entry.get())

            conn = self.get_connection()
            cur = conn.cursor()

            cur.execute("""
            INSERT INTO products
            (
            name,
            gsm,
            ply,
            moq,
            price,
            stock
            )
            VALUES
            (?, ?, ?, ?, ?, ?)
            """,
            (
            name,
            gsm,
            ply,
            moq,
            price,
            stock
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Product Added Successfully"
            )

            self.load_products()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def delete_product(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select a Product"
            )
            return

        product_id = self.tree.item(
            selected[0]
        )["values"][0]

        conn = self.get_connection()
        cur = conn.cursor()

        cur.execute(
            "DELETE FROM products WHERE id=?",
            (product_id,)
        )

        conn.commit()
        conn.close()

        self.load_products()

        messagebox.showinfo(
            "Deleted",
            "Product Removed"
        )


if __name__ == "__main__":
    ProductManager()