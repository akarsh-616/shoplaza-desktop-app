import sqlite3

DB_NAME = "shoplaza.db"


class ShoplazaBot:

    def __init__(self):
        self.customer_name = None

    def get_connection(self):
        return sqlite3.connect(DB_NAME)

    def get_response(self, message):

        msg = message.lower().strip()

        # Greetings

        if msg in ["hi", "hello", "hey"]:
            return (
                "👋 Welcome to Shoplaza!\n\n"
                "We are a Tissue Paper Manufacturer & Exporter.\n\n"
                "Type MENU to continue."
            )

        # Save Name

        elif msg.startswith("my name is"):

            self.customer_name = (
                msg.replace("my name is", "")
                .strip()
                .title()
            )

            return (
                f"Nice to meet you, "
                f"{self.customer_name}! 😊"
            )

        # Main Menu

        elif msg == "menu":

            return (
                "📋 SHOPLAZA MENU\n\n"
                "1️⃣ catalog\n"
                "2️⃣ search\n"
                "3️⃣ quotation\n"
                "4️⃣ export\n"
                "5️⃣ track ORD001\n"
                "6️⃣ contact\n"
                "7️⃣ help"
            )

        # Product Catalog

        elif msg == "catalog":

            return self.show_catalog()

        # Product Search

        elif msg.startswith("search"):

            keyword = msg.replace(
                "search", ""
            ).strip()

            return self.search_product(keyword)

        # Quotation

        elif msg == "quotation":

            return (
                "📄 QUOTATION REQUEST\n\n"
                "Please send:\n\n"
                "• Product Name\n"
                "• Quantity\n"
                "• Destination Country\n\n"
                "Our sales team will prepare a quotation."
            )

        # Export

        elif msg == "export":

            return (
                "🌎 EXPORT INFORMATION\n\n"
                "We export tissue products worldwide.\n\n"
                "Markets:\n"
                "• USA\n"
                "• Canada\n"
                "• Europe\n"
                "• UAE\n"
                "• Saudi Arabia\n"
                "• Australia\n\n"
                "MOQ depends on product type."
            )

        # Contact

        elif msg == "contact":

            return (
                "📞 CONTACT US\n\n"
                "Company: Shoplaza\n"
                "Phone: +91 9235841860\n"
                "Email: shoplaza6@gmail.com\n"
                "Support: Mon-Sat"
            )

        # Track Order

        elif msg.startswith("track"):

            order_id = (
                msg.replace("track", "")
                .strip()
                .upper()
            )

            return self.track_order(order_id)

        # Help

        elif msg == "help":

            return (
                "🆘 HELP MENU\n\n"
                "Try:\n\n"
                "menu\n"
                "catalog\n"
                "search tissue\n"
                "search kitchen\n"
                "quotation\n"
                "export\n"
                "track ORD001\n"
                "contact"
            )

        else:

            return (
                "❌ Sorry, I couldn't understand.\n\n"
                "Type HELP for available commands."
            )

    # -----------------------------
    # PRODUCT CATALOG
    # -----------------------------

    def show_catalog(self):

        conn = self.get_connection()
        cur = conn.cursor()

        cur.execute("""
        SELECT name, gsm, ply,
               moq, price
        FROM products
        """)

        products = cur.fetchall()

        conn.close()

        result = "🛒 PRODUCT CATALOG\n\n"

        for p in products:

            result += (
                f"📦 {p[0]}\n"
                f"GSM: {p[1]}\n"
                f"Ply: {p[2]}\n"
                f"MOQ: {p[3]}\n"
                f"Price: ₹{p[4]}\n\n"
            )

        return result

    # -----------------------------
    # SEARCH PRODUCT
    # -----------------------------

    def search_product(self, keyword):

        if keyword == "":
            return (
                "Please enter product name.\n\n"
                "Example:\n"
                "search tissue"
            )

        conn = self.get_connection()
        cur = conn.cursor()

        cur.execute("""
        SELECT name,
               gsm,
               ply,
               price
        FROM products
        WHERE lower(name)
        LIKE ?
        """, (f"%{keyword}%",))

        rows = cur.fetchall()

        conn.close()

        if len(rows) == 0:
            return "No products found."

        result = "🔍 SEARCH RESULTS\n\n"

        for r in rows:

            result += (
                f"{r[0]}\n"
                f"GSM: {r[1]}\n"
                f"Ply: {r[2]}\n"
                f"Price: ₹{r[3]}\n\n"
            )

        return result

    # -----------------------------
    # ORDER TRACKING
    # -----------------------------

    def track_order(self, order_id):

        conn = self.get_connection()
        cur = conn.cursor()

        cur.execute("""
        SELECT order_id,
               customer_name,
               product_name,
               quantity,
               status
        FROM orders
        WHERE order_id=?
        """, (order_id,))

        order = cur.fetchone()

        conn.close()

        if order:

            return (
                "📦 ORDER DETAILS\n\n"
                f"Order ID: {order[0]}\n"
                f"Customer: {order[1]}\n"
                f"Product: {order[2]}\n"
                f"Quantity: {order[3]}\n"
                f"Status: {order[4]}"
            )

        return "❌ Order not found."