from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
from urllib.parse import urlparse, parse_qs
import datetime, random
import csv
import os

# ---------------- GLOBAL CART ----------------
cart_file = "cart.csv"
cart = []

# Load cart from file at server start
if os.path.isfile(cart_file):
    with open(cart_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cart.append({
                "name": row["Item"],
                "quantity": int(row["Quantity"]),
                "price": float(row["Price"])
            })

# ---------------- PRODUCT PRICES ----------------
prices = {
    # Cakes
    "Chocolate Cake": 2200,
    "Chocolate Fudge Cake": 2800,
    "Red Velvet Cake": 3200,
    "Orange Zest Cake":2300,
    "Strawberry Delight Cake": 2600,
    "Black Forest Cake": 2800,
    "Mango Cake":2500,
    "Coffee Mocha Cake":2900,
    "Pineapple Cream Cake":2400,
    "Honey Almond Cake":2700,
    "Mango Bliss Cake":2500,
    "Three Milk Cake":3100,
    "Oreo Crunch Cake": 2900,
    "Rainbow Celebration Cake":3400,
    "Nutella Dream Cake":3500,
    # Cookies
    "Oatmeal Cookie":120,
    "Chocolate Chip Cookie":150,
    "Double Chocolate Cookie":170,
    "Peanut Butter Cookie":160,
    "Sugar Cookie":130,
    'Snickerdoodle Cookie':140,
    "Lemon Cookie":150,
    "White Chocolate Cookie":180,
    "Caramel Cookie":170,
    # Breads
    "Sourdough Bread":500,
    "Baguette":350,
    "Whole Wheat Bread":400,
    "Ciabatta":450,
    "Rye Bread":420,
    "Focaccia":480,
    "Multigrain Bread":500,
    "Brioche":550,
    "Bagel":250,
    "Pita Bread":200,
    "Pumpkin Bread":400,
    "Banana Bread":380,
    "Garlic Bread":300,
    "Ciabatta Rolls":350,
    # pastries
    "Butter Croissant":250,
    "Danish Pastry":300,
    "Chocolate Éclair":350,
    "Fruit Tart":400,
    "Cinnamon Roll":300,
    "Napoleon":450,
    "Macaron":200,
    "Apple Strudel":350,
    "Cream Puff":300,
    "Palmier":250,
    "Tartlet":300,
    "Profiterole":350,
    "Churros":200,
    "Palm Croissant":300,
    "Canelé":350,
    "Palm Tart":400,
    "Puff Pastry":300,
    # Cupcakes
    "Vanilla Cupcake": 150,
    "Chocolate Cupcake": 180,
    "Red Velvet Cupcake": 200,
    "Strawberry Cupcake": 180,
    "Lemon Cupcake": 170,
    "Coffee Cupcake": 200,
    "Nutella Cupcake":220,
    "Caramel Cupcake":180,
    "Matcha Cupcake":200,
    "Black Forest Cupcake":220,
    "Blueberry Cupcake":180,
    "Peanut Butter Cupcake":200,
    "Cookies & Cream Cupcake":220,
    "Carrot Cupcake":180,
    "Salted Caramel Cupcake":220,
    "Raspberry Cupcake":200,
    "Mint Chocolate Cupcake":220,
    "Mocha Cupcake":220,
    "Birthday Cupcake":250,
    # Cookies 
    "Chocolate Chip Cookie":150,
    "Oatmeal Cookie":120,
    "Double Chocolate Cookie":170,
    "Peanut Butter Cookie":160,
    "Sugar Cookie":130,
    "Snickerdoodle Cookie":140,
    "Lemon Cookie":150,
    "White Chocolate Cookie":180,
    "Caramel Cookie":170,
    # Sundae/ Icecreams
    "Chocolate Fudge Sundae":450,
    "Vanilla Sundae":380,
    "Almond Vanilla Sundae":480,
    "Strawberry Sundae":400,
    "Pumpkin Sundae":480,
    "Avocado Sundae":480,
    # Icreams
    "Strawberry icecream":400,
    "Pistachio icecream":400,
    "Pistachio icecream":500,
    "Mango icecream":400,
    "Mix Scoop icecream":750,
    "Vanilla icecream":400,
    # Croissants
    "Classic Butter Croissant":180,
    "Chocolate Croissant":220,
    "Almond Croissant":240,
    "Cheese Croissant":210,
    "Strawberry Croissant":230,
    "Vanilla Cream Croissant":230,
    "Hazelnut Croissant":250,
    "Hazelnut Croissant":210,
    "Blueberry Croissant":240,
    "Honey Croissant":200,
    "Nutella Croissant":260,
    "Pistachio Croissant":270,
    "Caramel Croissant":240,
    "Lemon Croissant":220,
    "Mini Croissant":150,
    # pizzas
    # Special items
    "Signature Butter pastry":450,
    "Chocolate Éclair":350,
    "Berry Tart":500,
    "Chocolate Tart":520,
    "Pumpkin Mighty Cake":420,
    "Special Caramel Cake":420,
    "Lavendar Pastry":420,
    "Three Milk Pastry":420,
    "Signature White Milk Pastry":420,
    "Special Rose Pastry":420,
    "Mango Tart":420,
    "Fruit Tart":420,
    "Blueberry Tart":420,
    "Red delight":420,
    "Mushroom Tart":420,
    "Cheese Tart":420,
    "Purple Dolly Cake":420,
    "Cute Vanilla Cake":420,
    "Lavendar Cake":420,
    "Cute Strawberry Cake":420,
    "White Berry Cake":420,
    "Pink Small Cake":420,
    "Santa Cookie":420,
    "Peach Cake":420,
    "Orange loaf":420,
    "Choclate filled Sponge":420,
    "Special Carrot Pie":420,
    "Strawberry Signature Moth":420,
    # Muffins
    "Chocolate Muffin":250,
    "Blueberry Muffin":280,
    "Almond Muffin":280,
    "Orange Muffin":280,
    "Carmel Muffin":280,
    "Chocolate Chip Muffin":280,
    # Macrons
    "Chocolate Macaron":180,
    "Vanilla Macaron":170,
    "Strawberry Macaron":190,
    "Pistachio Macaron":200,
    "Coffee Macaron":190,
    "Blue berry & Red berry Macaron":190,
    # protein bars
    "Chocolate Peanut":500,
    "Almond Crunch":550,
    "Berry Blast":500,
    "Caramel Nut":500,
    "Almond Crunch":550,
    "Power Crunch":500,
    "Gainz":550,
    "Muscle Up":500,
    # pies
    "Apple Pie":600,
    "Cherry Pie":650,
    "Pecan Pie":650,
    "Chocolate Pie":600,
    "Marshmalllow Pie":900,
    "Strawberry Pie":700,
    "Coconut Pie":750,
    "Fruit Pie":700,
    # Vegan Food
    "Avocado Toast":700,
    "Veggie Vision":1200,
    "Chia Pudding":750,
    "Oatmeal Bowl":1100,
    "Hummus Veggie Sandwich":1200,
    "BBQ Sandwich":1200,
    "Falafel Wrap":1100,
    "Chickpea Salad Wrap":1100,
    "Vegan Banana Bread":500,
    "Vegan Garlic Bread":350,
    "Cheese Bread":500,
    "Oat Cookies":350,
    "Vegan Brownie":550,
    "Vegan Mocha Brownie":600,
    "Coconut Pudding":600,
    "Green Spinach Pasta":500,
    # Sanwiches
    "Veggie Club":450,
    "Grilled Vegetable":500,
    "Cheese Delight":500,
    "Paneer Tikka":500,
    "Chicken Club":600,
    "Spicy Chicken":600,
    "Avocado Bacon":600,
    "BBQ Chicken":650,
    "Veggie Club":550,
    "Grilled Vegetable":650,
    "Cheese Delight":650,
    "Paneer Tikka":650,
    "Chicken double Club":700,
    "Spicy Thai Chicken":750,
    "Avocado puree Bacon":650,
    "BBQ Thai Chicken":700,
    "Mediterranean":900,
    "Tuna Delight":850,
    "Smoked Salmon":900,
    "Chicken Pesto":800,
    "Chicken Bacon":850,
    "Deluxe Special":1000,
    "BBQ Burger":900,
    "Italian Special":800,
    # Seasonal
    "Hot Tomato Soup":450,
    "Cinnamon Rolls":420,
    "Gingerbread Cookies":380,
    "Hot Chocolate Muffin":380,
    'Classic Hot Noodles Bowl':300,
    "Samosa":200,
    "Cheese Rolls":550,
    "Thai Chilli Soup":550,
    "Mango Cheesecake":600,
    "Fresh Fruit Tart":520,
    'Lemon Iced Tea':280,
    'Boba Tea':450,
    "Coconut juice":350,
    'Special berry icecream':600,
    'Healthy Oat Bowl':600,
    "Mango puree":600,
    # all
    "Special Ham Pizza Medium":1200,
    "Pumpkin Pie":450,
    "Mojito Cocktail":550,
    "Mango Cake":2200,
    "Coffee Cake":200,
    "Lemon Cake":2150,
    "Fruit Cake":2550,
    "Caramel Cake":2480,
    "Matcha Cake":2500,
    "Mocha Cake":2520,
    "Coconut Cake":2470,
    "Mocha Pastry":500,
    "Cranberry Orange Loaf":650,
    "Black Forest Cake":2500,
    "Blueberry Muffin":400,
    "Strawberry Cupcake":300,
    "Vanilla Ice Cream":450,
    "Chocolate Muffin":500,
    "Coffee Muffin":520,
    # deals
    # DEAL ITEMS
    "Cheese Rolls": 500,          # final price (discounted / BOGO)
    "Cinnamon Rolls": 430,
    "Gingerbread Cookies": 380,
    "Boba Tea": 450,
    "Fresh Fruit Tart": 520,
    "Mango Cheesecake": 600,
    "Fajita Pizza": 1010,
    "Chocolate Sundae": 430
    
    
}
# ---------------- DRINK PRICES (SIZE BASED) ----------------
drink_prices = {
    "Espresso": {
        "small": 500,
        "medium": 600,
        "large": 700
    },
    "Cappuccino": {
        "small": 550,
        "medium": 650,
        "large": 750
    },
    "Latte": {
        "small": 600,
        "medium": 700,
        "large": 800
    },
    "Mocha":{
        "small":550,
        "medium":650,
        "large":750
    },
    "Glace Coffee":{
        "small":500,
        "medium":600,
        "large":700

    },
    "Americano": {
        "small": 500,
        "medium": 600,
        "large": 700
    },
    "Iced Coffee": {"small": 500, "medium": 600, "large": 700},
    "Iced Latte": {"small": 500, "medium": 600, "large": 700},
    "Lemonade": {"small": 500, "medium": 600, "large": 700},
    "Iced Tea": {"small": 500, "medium": 600, "large": 700},
    "Strawberry Bash": {"small": 500, "medium": 600, "large": 700},
    "Orange Bash": {"small": 500, "medium": 600, "large": 700},
    "Cold Mocha":{"small":500,"medium":600,"large":700},
    "Berry Blast":{"small":300,"medium":400,"large":600},
    "Mango Magic":{"small":300,"medium":400,"large":600},
    "Green Goddess":{"small":300,"medium":400,"large":600},
    "Tropical Twist":{"small":300,"medium":400,"large":600},
    "Fruit Toogle":{"small":300,"medium":400,"large":600},
    "Blue berry smoothie":{"small":300,"medium":400,"large":600},
    "Mango Iced Smoothie":{"small":300,"medium":400,"large":600},
    "Avocado Pure":{"small":300,"medium":400,"large":600},
    "Slush":{"small":350,"medium":400,"large":450},
    "Cold strawberry latte":{"small":350,"medium":400,"large":450},
    "Lemonade":{"small":350,"medium":400,"large":450},
    "Mint Mojito Mocktail":{"small":350,"medium":400,"large":450},
    "Mocha Frappe":{"small":400,"medium":500,"large":500},
    "Caramel Frappe":{"small":400,"medium":500,"large":500},
    "Vanilla Strawberry Frappe":{"small":400,"medium":500,"large":500},
    "Matcha Green Tea Frappe":{"small":400,"medium":500,"large":500},
    "Blue berry Frappe":{"small":400,"medium":500,"large":500},
    "Fruity cocktail Frape":{"small":400,"medium":500,"large":500},
    "Black Bean Frappe":{"small":400,"medium":500,"large":500},
}
pizza_prices={"Margherita Pizza":{
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Farmhouse": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Veggie Delight": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Paneer Tikka": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Mexican Green Wave": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Pepperoni": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Chicken Fiesta": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Non-Veg Supreme": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "BBQ Chicken": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Meat Lovers": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Cheese Burst": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Mexican Wave": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Truffle Magic": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Italian Delight": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Deluxe Special": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Cheese Burst": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Cheesy fight": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Cheese Bite": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Supreme Cheese": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Cheese Site": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Mockba Pizza": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Middle Eastern Chicken Pizza": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Tandoori Pizza": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Zapiekanka": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    "Caprina Pizza": {
        "small": 800,
        "medium": 1200,
        "large": 1600
    },
    
}


topping_price = {
    "extra_cheese": 150,
    "olives": 100
}


# ---------------- DRINK ADD-ONS ----------------
addon_prices = {
    "none": 0,
    "extra_shot": 100,
    "almond_milk": 150,
    "whipped_cream": 120
}

# ---------------- HELPER FUNCTIONS ----------------
def save_cart():
    with open(cart_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Item", "Quantity", "Price"])
        for i in cart:
            writer.writerow([i["name"], i["quantity"], i["price"]])

def save_addresses(customer_name, phone, email, address):
    file_exists = os.path.isfile("addresses.csv")
    with open("addresses.csv","a",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        if not file_exists:
            w.writerow(["CustomerName","Phone","Email","Address"])
        w.writerow([customer_name,phone,email,address])

def generate_invoice(order_id, cart_items, total_amount):
    if not os.path.exists("orders"):
        os.makedirs("orders")
    invoice_file = f"orders/{order_id}.csv"
    with open(invoice_file,"w",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Item","Quantity","UnitPrice","Subtotal"])
        for item in cart_items:
            subtotal = item["price"]*item["quantity"]
            w.writerow([item["name"],item["quantity"],item["price"],subtotal])
        w.writerow([])
        w.writerow(["","","Total",total_amount])

# ---------------- HANDLER ----------------
class Handler(BaseHTTPRequestHandler):

    # ---------- HEAD ---------- (Cart Handler)
    def do_HEAD(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path in ["/cart", "/cart.html"]:
            self.send_response(200)
            cart_count = sum(i["quantity"] for i in cart)
            self.send_header("X-Cart-Count", str(cart_count))
            self.end_headers()
            return
        self.send_response(404)
        self.end_headers()

    # ---------- GET ----------
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        # -------- SEARCH PAGE --------
        if path.startswith("/search"):
            self.send_response(200)
            self.send_header("Content-type","text/html; charset=utf-8")
            self.end_headers()
            qs = parse_qs(parsed.query)
            query = (qs.get("q") or qs.get("query") or [""])[0].lower()
            results = []

            # -------- CATEGORY FILTERS --------
            if "cake" in query:
                for name in prices:
                    if "cake" in name.lower():
                        results.append((name, prices[name]))

            elif "cookie" in query:
                for name in prices:
                    if "cookie" in name.lower():
                        results.append((name, prices[name]))

            elif "pastry" in query:
                for name in prices:
                    if "pastry" in name.lower():
                        results.append((name, prices[name]))

            elif "cupcake" in query:
                for name in prices:
                    if "cupcake" in name.lower():
                        results.append((name, prices[name]))

            elif "muffin" in query:
                for name in prices:
                    if "muffin" in name.lower():
                        results.append((name, prices[name]))

            elif "drink" in query or "coffee" in query or "tea" in query or "sundae" in query or "icecream" in query:
                for name in drink_prices:
                    results.append((name, drink_prices[name]['small']))

            elif "pizza" in query:
                for name in pizza_prices:
                    results.append((name, pizza_prices[name]['small']))

            else:
                # Fallback: search by name substring
                for name in prices:
                    if query in name.lower():
                        results.append((name, prices[name]))
                for name in drink_prices:
                    if query in name.lower():
                        results.append((name, drink_prices[name]['small']))
                for name in pizza_prices:
                    if query in name.lower():
                        results.append((name, pizza_prices[name]['small']))

            if not results:
                self.wfile.write("<h3 style='color:#4e342e; text-align:center;'>No items found 😞</h3>".encode())
                return

            # Build HTML results
            html = f"""
            <html>
            <head>
            <title>Search Results</title>
            <style>
                body{{font-family:Arial; background:#efebe9; color:#3e2723; padding:30px;}}
                h2{{color:#6d4c41; text-align:center;}}
                ul{{list-style:none; padding:0; max-width:700px; margin:auto;}}
                li{{background:#d7ccc8; margin:10px 0; padding:15px 20px; border-radius:12px;
                    display:flex; justify-content:space-between; align-items:center;}}
                .item-name{{font-weight:bold; font-size:16px;}}
                .buttons{{display:flex; align-items:center; gap:5px;}}
                button{{padding:5px 10px; background:#6d4c41; color:white; border:none; border-radius:8px; cursor:pointer;}}
                button:hover{{background:#5d4037;}}
                .qty{{margin:0 5px; font-weight:bold;}}
            </style>
            </head>
            <body>
            <h2>Search Results for '{query}'</h2>
            <ul>
            """

            # Append each result
            for name, price in results:
                qty = 0
                for c in cart:
                    if c["name"] == name:
                        qty = c["quantity"]
                        break

                html += f"""
                <li>
                    <span class='item-name'>{name} - Rs {price}</span>
                    <div class='buttons'>
                        <form method='POST' action='/add_to_cart'>
                            <input type='hidden' name='item' value='{name}'>
                            <input type='hidden' name='quantity' value='1'>
                            <button type='submit'>Add to Cart</button>
                        </form>
                        <span class='qty'>In Cart: {qty}</span>
                        <form method='POST' action='/update_cart'>
                            <input type='hidden' name='item' value='{name}'>
                            <button type='submit' name='action' value='increase'>+</button>
                            <button type='submit' name='action' value='decrease'>-</button>
                        </form>
                    </div>
                </li>
                """

            html += "</ul></body></html>"
            self.wfile.write(html.encode())
            return



        if path in ["/cart","/cart.html"]:
            self.send_response(200)
            self.send_header("Content-type","text/html; charset=utf-8")
            cart_count = sum(i["quantity"] for i in cart)
            self.send_header("X-Cart-Count", str(cart_count))
            self.end_headers()
            total = sum(i["price"]*i["quantity"] for i in cart)
            html = """
            <!DOCTYPE html><html><head><title>Your Cart</title><style>
            body{font-family:Arial;background:#f5f0e6;padding:40px;color:#3e2723;}
            h1{color:#6d4c41;} ul{list-style:none;padding:0;}
            li{background:#d7ccc8;margin:10px 0;padding:15px 20px;border-radius:12px;
            display:flex;justify-content:space-between;align-items:center;}
            button{padding:8px 16px;margin-left:5px;background:#6d4c41;color:white;border:none;border-radius:8px;cursor:pointer;}
            button:hover{background:#5d4037;}
            .total{font-size:20px;font-weight:bold;margin-top:20px;color:#6d4c41;}
            .empty{font-style:italic;color:#888;margin-top:20px;}
            form.checkout{margin-top:20px;}
            form.checkout button{font-size:16px;padding:12px 24px;}
            </style></head><body>
            <h1>🛒 Your Cart</h1><ul>
            """
            if not cart:
                html += """<p class='empty'>Your cart is empty. Add some delicious treats! 🍰🍕</p>
                <a href='/index.html'><button style='padding:12px 24px;font-size:16px;'>Order Now</button></a>"""
            else:
                for item in cart:
                    subtotal = item["price"]*item["quantity"]
                    html += f"""
                    <li>{item['name']} × {item['quantity']} <span>Rs {subtotal}</span>
                    <form method='POST' action='/update_cart' style='display:inline'>
                    <input type='hidden' name='item' value='{item['name']}'>
                    <button type='submit' name='action' value='decrease'>-</button>
                    <button type='submit' name='action' value='increase'>+</button>
                    </form></li>"""
                html += f"</ul><div class='total'>Total: Rs {total}</div>"
                html += """<form method='GET' action='/checkout.html' class='checkout'>
                    <button type='submit'>Checkout</button></form>"""
            html += "</body></html>"
            self.wfile.write(html.encode())
            return

        elif path == "/checkout.html":
            self.send_response(200)
            self.send_header("Content-type","text/html; charset=utf-8")
            self.end_headers()
            total = sum(i["price"]*i["quantity"] for i in cart)
            html = f"""
            <!DOCTYPE html><html><head><title>Checkout</title><style>
            body{{font-family:Arial;background:#f5f0e6;padding:40px;color:#3e2723;}}
            h1{{text-align:center;color:#6d4c41;margin-bottom:30px;}}
            .checkout-box{{max-width:600px;margin:auto;background:#d7ccc8;padding:30px;border-radius:16px;}}
            label{{font-weight:bold;display:block;margin-top:15px;}}
            input,textarea,select{{width:100%;padding:10px;border-radius:8px;border:none;margin-top:5px;font-size:14px;}}
            textarea{{resize:none;height:80px;}}
            .btn{{margin-top:25px;width:100%;padding:14px;font-size:16px;background:#6d4c41;color:white;border:none;border-radius:10px;cursor:pointer;}}
            .btn:hover{{background:#5d4037;}}
            .cart-item{{margin-bottom:8px;}}
            </style></head><body>
            <h1>🧾 Checkout</h1>
            <div class='checkout-box'>
                <h2>Order Summary</h2><ul>"""
            for i in cart:
                html += f"<li class='cart-item'>{i['name']} × {i['quantity']} = Rs {i['price']*i['quantity']}</li>"
            html += f"</ul><p><strong>Total: Rs {total}</strong></p>"
            html += """
            <form method='POST' action='/checkout'>
            <label>Full Name</label><input type='text' name='name' placeholder='Your Name' required>
            <label>Phone Number</label><input type='text' name='phone' placeholder='03XX-XXXXXXX' required>
            <label>Email</label><input type='email' name='email' placeholder='example@gmail.com' required>
            <label>Delivery Address</label><textarea name='address' placeholder='House No, Street, Area, City' required></textarea>
            <label>Payment Method</label>
            <select name='payment' required>
                <option value='Cash on Delivery'>Cash on Delivery</option>
                <option value='Card'>Debit/Credit Card</option>
                <option value='Easypaisa'>Easypaisa</option>
                <option value='JazzCash'>JazzCash</option>
            </select>
            <button type='submit' class='btn'>Confirm Order</button>
            </form></div></body></html>"""
            self.wfile.write(html.encode())
            return

        # Serve normal files
        file_path = "index.html" if path in ["/","/index.html"] else path.lstrip("/")
        try:
            with open(file_path,"rb") as f:
                self.send_response(200)
                if file_path.endswith(".css"): self.send_header("Content-type","text/css")
                elif file_path.endswith(".js"): self.send_header("Content-type","application/javascript")
                elif file_path.endswith((".jpg",".jpeg",".png",".webp")): self.send_header("Content-type","image/jpeg")
                else: self.send_header("Content-type","text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(f.read())
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not found")

    # ---------- POST ----------
    def do_POST(self):
        global cart
        length = int(self.headers.get("Content-Length",0))
        data = self.rfile.read(length).decode()
        form = urllib.parse.parse_qs(data)

        # -------- SIGNUP --------
        if self.path == "/signup":
            username = form.get("username",[""])[0]
            email = form.get("email",[""])[0]
            password = form.get("password",[""])[0]
            new_file = not os.path.isfile("users.csv")
            with open("users.csv","a",newline="",encoding="utf-8") as f:
                w = csv.writer(f)
                if new_file: w.writerow(["Username","Email","Password"])
                w.writerow([username,email,password])
            self.send_response(302)
            self.send_header("Location","/login.html")
            self.end_headers()
            return

        # -------- LOGIN --------
        elif self.path == "/login":
            username = form.get("username",[""])[0]
            password = form.get("password",[""])[0]
            valid = False
            if os.path.isfile("users.csv"):
                with open("users.csv",encoding="utf-8") as f:
                    r = csv.reader(f)
                    next(r,None)
                    for row in r:
                        if row[0]==username and row[2]==password:
                            valid=True
                            break
            if valid:
                self.send_response(302)
                self.send_header("Location","/index.html")
            else:
                self.send_response(200)
                self.send_header("Content-type","text/html")
                self.end_headers()
                self.wfile.write(b"Invalid login")
                return
            self.end_headers()
            return

        # -------- CONTACT --------
        elif self.path == "/submit_contact":
            name = form.get("name",[""])[0]
            email = form.get("email",[""])[0]
            msg = form.get("message",[""])[0]
            new_file = not os.path.isfile("contacts.csv")
            with open("contacts.csv","a",newline="",encoding="utf-8") as f:
                w = csv.writer(f)
                if new_file: w.writerow(["Name","Email","Message"])
                w.writerow([name,email,msg])
            self.send_response(302)
            self.send_header("Location","/thankyou.html")
            self.end_headers()
            return

        # -------- REVIEW --------
        elif self.path == "/submit-review":
            name = form.get("name",[""])[0]
            email = form.get("email",[""])[0]
            rating = form.get("rating",[""])[0]
            review = form.get("review",[""])[0]
            new_file = not os.path.isfile("reviews.csv")
            with open("reviews.csv","a",newline="",encoding="utf-8") as f:
                w = csv.writer(f)
                if new_file: w.writerow(["Name","Email","Rating","Review"])
                w.writerow([name,email,rating,review])
            self.send_response(302)
            self.send_header("Location","/thankyou.html")
            self.end_headers()
            return

        # -------- ADD TO CART --------
        elif self.path == "/add_to_cart":
            item = form.get("item",[""])[0]
            qty = int(form.get("quantity",["1"])[0])
            size = form.get("size",[""])[0]
            addon = form.get("addon",["none"])[0]

            if item in drink_prices:
                base_price = drink_prices[item][size]
                addon_price = addon_prices.get(addon,0)
                unit_price = base_price + addon_price
                cart_name = f"{item} ({size})" if addon=="none" else f"{item} ({size}, {addon.replace('_',' ').title()})"
            elif item in pizza_prices:
                size_price = pizza_prices[item][size]
                toppings = form.get("toppings",[])
                topping_cost = sum(topping_price.get(t,0) for t in toppings)
                unit_price = size_price + topping_cost
                cart_name = f"{item} ({size}, {', '.join(t.replace('_',' ').title() for t in toppings)})" if toppings else f"{item} ({size})"
            elif item in prices:
                unit_price = prices[item]
                cart_name = item
            else:
                try:
                    unit_price = float(form.get("price",["0"])[0])
                    cart_name = item
                except:
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(b"Item not found")
                    return

            for c in cart:
                if c["name"]==cart_name:
                    c["quantity"]+=qty
                    break
            else:
                cart.append({"name":cart_name,"price":unit_price,"quantity":qty})
            save_cart()
            self.send_response(302)
            self.send_header("Location",self.headers.get("Referer","/index.html"))
            self.end_headers()
            return

        # -------- UPDATE CART --------
        elif self.path == "/update_cart":
            item_name = form.get("item",[""])[0]
            action = form.get("action",[""])[0]
            for c in cart:
                if c["name"]==item_name:
                    if action=="increase": c["quantity"]+=1
                    elif action=="decrease":
                        c["quantity"]-=1
                        if c["quantity"]<=0: cart.remove(c)
                    break
            save_cart()
            self.send_response(302)
            self.send_header("Location","/cart.html")
            self.end_headers()
            return

        # -------- CHECKOUT --------
        elif self.path == "/checkout":
            if cart:
                order_id = f"ORD{random.randint(1000,9999)}"
                now = datetime.datetime.now()
                order_date = now.strftime("%Y-%m-%d")
                order_time = now.strftime("%H:%M:%S")

                customer_name = form.get("name",[""])[0]
                customer_phone = form.get("phone",[""])[0]
                customer_email = form.get("email",[""])[0]
                customer_address = form.get("address",[""])[0]
                payment_method = form.get("payment",[""])[0]

                total_amount = sum(i["price"]*i["quantity"] for i in cart)

                # Save addresses
                save_addresses(customer_name, customer_phone, customer_email, customer_address)

                # Generate per-order invoice
                generate_invoice(order_id, cart, total_amount)

                # Save main order metadata + items
                main_orders_file = "orders.csv"
                new_file = not os.path.isfile(main_orders_file)
                with open(main_orders_file,"a",newline="",encoding="utf-8") as f:
                    w = csv.writer(f)
                    if new_file:
                        w.writerow(["OrderID","Date","Time","CustomerName","Phone","Email","PaymentMethod","ItemName","Quantity","UnitPrice","Subtotal","Total"])
                    for item in cart:
                        subtotal = item["price"]*item["quantity"]
                        w.writerow([
                            order_id, order_date, order_time, customer_name, customer_phone, customer_email,
                            payment_method, item["name"], item["quantity"], item["price"], subtotal, total_amount
                        ])

                cart.clear()
                save_cart()

            self.send_response(302)
            self.send_header("Location", f"/thankyou.html?order_id={order_id}")
            self.end_headers()
            return
# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    from http.server import HTTPServer

    server_address = ("localhost", 8000)
    server = HTTPServer(server_address, Handler)
    print("Server running at http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
