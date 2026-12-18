from flask import Flask, render_template, session, redirect, url_for, jsonify

app = Flask(__name__)
app.secret_key = "local-demo-only-change-before-real-use"

PRODUCTS = [
    {"id": 1, "name": "Everyday Backpack", "category": "Accessories", "price": 1499, "description": "A practical everyday backpack."},
    {"id": 2, "name": "Wireless Headphones", "category": "Electronics", "price": 2299, "description": "Comfortable headphones for daily use."},
    {"id": 3, "name": "Running Shoes", "category": "Fashion", "price": 3199, "description": "Lightweight shoes for daily runs."},
    {"id": 4, "name": "Stainless Water Bottle", "category": "Home", "price": 599, "description": "Reusable insulated bottle."},
]

def get_cart_items():
    cart = session.get("cart", {})
    result = []
    for product in PRODUCTS:
        quantity = int(cart.get(str(product["id"]), 0))
        if quantity:
            result.append({**product, "quantity": quantity, "subtotal": quantity * product["price"]})
    return result

@app.get("/")
def index():
    count = sum(int(value) for value in session.get("cart", {}).values())
    return render_template("index.html", products=PRODUCTS, cart_count=count)

@app.post("/cart/add/<int:product_id>")
def add_to_cart(product_id):
    if not any(p["id"] == product_id for p in PRODUCTS):
        return "Product not found", 404
    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = int(cart.get(key, 0)) + 1
    session["cart"] = cart
    return redirect(url_for("index"))

@app.get("/cart")
def cart():
    items = get_cart_items()
    total = sum(item["subtotal"] for item in items)
    return render_template("cart.html", items=items, total=total)

@app.post("/cart/remove/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.post("/checkout")
def checkout():
    if not get_cart_items():
        return redirect(url_for("cart"))
    session["cart"] = {}
    return render_template("checkout.html")

@app.get("/health")
def health():
    return jsonify(status="healthy", service="retailmart-web"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
