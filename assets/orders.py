import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
import sqlite3

# ---------------- DATABASE ----------------

conn = sqlite3.connect("shoplaza.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY,
name TEXT,
price INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS orders(
order_id TEXT PRIMARY KEY,
customer TEXT,
status TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
name TEXT
)
""")

# Demo Products
products = [
(1,"Facial Tissue Box",80),
(2,"Toilet Tissue Roll",45),
(3,"Paper Napkins",60),
(4,"Kitchen Roll",120),
(5,"Jumbo Tissue Roll",350)
]

for p in products:
    cur.execute("INSERT OR IGNORE INTO products VALUES(?,?,?)",p)

orders = [
("ORD001","John","Shipped"),
("ORD002","Sarah","Processing"),
("ORD003","David","Delivered")
]

for o in orders:
    cur.execute("INSERT OR IGNORE INTO orders VALUES(?,?,?)",o)

conn.commit()

# ---------------- BOT ----------------

username = ""

def get_bot_response(msg):

    global username

    msg = msg.lower().strip()

    if msg.startswith("my name is"):

        username = msg.replace("my name is","").strip().title()

        cur.execute("DELETE FROM users")
        cur.execute("INSERT INTO users VALUES(?)",(username,))
        conn.commit()

        return f"Nice to meet you, {username}! 😊"

    elif msg in ["hi","hello","hey"]:

        return (
            "Welcome to Shoplaza!\n\n"
            "Type MENU to see available options."
        )

    elif msg == "menu":

        return (
            "📱 SHOPLAZA MENU\n\n"
            "1. catalog\n"
            "2. offers\n"
            "3. contact\n"
            "4. track ORD001\n"
            "5. help"
        )

    elif msg == "catalog":

        cur.execute("SELECT * FROM products")

        data = cur.fetchall()

        text = "🛒 PRODUCT CATALOG\n\n"

        for item in data:
            text += f"{item[0]}. {item[1]} - ₹{item[2]}\n"

        return text

    elif msg.startswith("track"):

        parts = msg.split()

        if len(parts) < 2:
            return "Example: track ORD001"

        orderid = parts[1].upper()

        cur.execute(
            "SELECT * FROM orders WHERE order_id=?",
            (orderid,)
        )

        order = cur.fetchone()

        if order:

            return (
                f"📦 Order ID: {order[0]}\n"
                f"Customer: {order[1]}\n"
                f"Status: {order[2]}"
            )

        return "Order not found."

    elif msg == "offers":

        return (
            "🔥 TODAY'S OFFERS\n\n"
            "• Buy 10 Tissue Boxes Get 1 Free\n"
            "• 10% Off on Jumbo Rolls\n"
            "• Free Shipping Above ₹2000"
        )

    elif msg == "contact":

        return (
            "📞 CONTACT US\n\n"
            "Phone: +91 9235841860\n"
            "Email: shoplaza6@gmail.com"
        )

    elif msg == "help":

        return (
            "Try:\n"
            "menu\n"
            "catalog\n"
            "offers\n"
            "contact\n"
            "track ORD001"
        )

    return "Sorry, I didn't understand. Type MENU."

# ---------------- GUI ----------------

root = tk.Tk()
root.title("Shoplaza Chatbot")
root.geometry("700x600")

chat_area = ScrolledText(root,font=("Arial",11))
chat_area.pack(fill="both",expand=True,padx=10,pady=10)

chat_area.insert(
    tk.END,
    "🤖 Welcome to Shoplaza!\nType MENU to continue.\n\n"
)

bottom_frame = tk.Frame(root)
bottom_frame.pack(fill="x",padx=10,pady=10)

entry = tk.Entry(bottom_frame,font=("Arial",12))
entry.pack(side="left",fill="x",expand=True,padx=(0,10))

def send_message(event=None):

    user_msg = entry.get().strip()

    if user_msg == "":
        return

    chat_area.insert(tk.END,f"🧑 You: {user_msg}\n")

    bot_reply = get_bot_response(user_msg)

    chat_area.insert(tk.END,f"🤖 Bot: {bot_reply}\n\n")

    chat_area.see(tk.END)

    entry.delete(0,tk.END)

send_btn = ttk.Button(
    bottom_frame,
    text="Send",
    command=send_message
)

send_btn.pack(side="right")

entry.bind("<Return>",send_message)

root.mainloop()