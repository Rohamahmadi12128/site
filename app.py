
from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

products = [
    {"id": 1, "name": "لپ تاپ", "price": 200000000, "emoji": "💻"},
    {"id": 2, "name": "هدفون", "price": 50000000, "emoji": "🎧"},
    {"id": 3, "name": "موبایل", "price": 300000000, "emoji": "📱"},
    {"id": 4, "name": "ساعت هوشمند", "price": 30000000, "emoji": "⌚"},
    {"id":5,  "name": "اینرنت برای کلاس","price":230000000, "emoji": "💻"},
]

cart = []

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<title>فروشگاه من</title>
<style>
body {
    margin: 0;
    font-family: Tahoma;
    background: #eaeded;
}
header {
    background: #131921;
    color: white;
    padding: 20px;
    display: flex;
    justify-content: space-between;
}
header h2 { margin: 0; }
.search {
    padding: 10px;
    width: 40%;
}
.container {
    padding: 25px;
}
.products {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(200px,1fr));
    gap: 20px;
}
.product {
    background: white;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
}
.emoji { font-size: 65px; }
.price { color: #b12704; font-weight: bold; }
button {
    background: #febd69;
    border: 0;
    padding: 12px 20px;
    border-radius: 6px;
    cursor: pointer;
}
a { color: white; text-decoration: none; }
</style>
</head>
<body>

<header>
<h2>🛒 فروشگاه من</h2>
<form>
<input class="search" name="q" placeholder="جستجوی محصولات...">
</form>
<a href="/cart">سبد خرید ({{ count }})</a>
</header>

<div class="container">
<h2>محصولات فروشگاه</h2>
<div class="products">
{% for p in products %}
<div class="product">
<div class="emoji">{{ p.emoji }}</div>
<h3>{{ p.name }}</h3>
<p class="price">{{ "{:,}".format(p.price) }} تومان</p>
<form action="/add/{{ p.id }}" method="post">
<button>افزودن به سبد خرید</button>
</form>
</div>
{% endfor %}
</div>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    q = request.args.get("q", "")
    filtered = [p for p in products if q in p["name"]]
    return render_template_string(
        HTML, products=filtered, count=len(cart)
    )

@app.route("/add/<int:id>", methods=["POST"])
def add(id):
    if any(p["id"] == id for p in products):
        cart.append(id)
    return redirect("/")

@app.route("/cart")
def show_cart():
    items = [p for p in products if p["id"] in cart]
    total = sum(p["price"] for p in items)
    return f"""
    <body dir="rtl" style="font-family:Tahoma;padding:30px">
    <h2>🛒 سبد خرید</h2>
    {''.join(f'<p>{p["name"]} - {p["price"]:,} تومان</p>' for p in items)}
    <h3>مجموع: {total:,} تومان</h3>
    <a href="/">بازگشت به فروشگاه</a>
    </body>
    """

if __name__ == "__main__":
    app.run(debug=True)
