import tkinter as tk
from tkinter import scrolledtext
from chatbot import ShoplazaBot

# ------------------------
# Create Bot
# ------------------------

bot = ShoplazaBot()

# ------------------------
# GUI
# ------------------------

root = tk.Tk()

root.title("Shoplaza Customer Support")
root.geometry("900x650")
root.configure(bg="#f0f2f5")

# ------------------------
# Header
# ------------------------

header = tk.Label(
    root,
    text="🧻 SHOPLAZA - Tissue Paper Export Assistant",
    font=("Arial", 16, "bold"),
    bg="#075E54",
    fg="white",
    pady=12
)

header.pack(fill=tk.X)

# ------------------------
# Chat Area
# ------------------------

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Calibri", 12),
    bg="white"
)

chat_area.pack(
    padx=10,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

chat_area.insert(
    tk.END,
    "🤖 Welcome to Shoplaza!\n\n"
    "Type HI or MENU to get started.\n\n"
)

chat_area.config(state=tk.DISABLED)

# ------------------------
# Bottom Frame
# ------------------------

bottom_frame = tk.Frame(root)

bottom_frame.pack(
    fill=tk.X,
    padx=10,
    pady=10
)

# ------------------------
# Message Box
# ------------------------

message_entry = tk.Entry(
    bottom_frame,
    font=("Calibri", 12)
)

message_entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0, 10)
)

# ------------------------
# Send Function
# ------------------------

def send_message(event=None):

    user_message = message_entry.get().strip()

    if user_message == "":
        return

    # Show User Message

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(
        tk.END,
        f"🧑 You:\n{user_message}\n\n"
    )

    # Bot Response

    response = bot.get_response(user_message)

    chat_area.insert(
        tk.END,
        f"🤖 Shoplaza:\n{response}\n\n"
    )

    chat_area.config(state=tk.DISABLED)

    chat_area.see(tk.END)

    message_entry.delete(0, tk.END)

# ------------------------
# Send Button
# ------------------------

send_button = tk.Button(
    bottom_frame,
    text="Send",
    font=("Arial", 11, "bold"),
    bg="#25D366",
    fg="white",
    command=send_message
)

send_button.pack(side=tk.RIGHT)

# ------------------------
# Enter Key Support
# ------------------------

message_entry.bind(
    "<Return>",
    send_message
)

# ------------------------
# Focus Cursor
# ------------------------

message_entry.focus()

# ------------------------
# Run App
# ------------------------

root.mainloop()