from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    fruits = [
        {
            "name": "Strawberries",
            "price": "$3.99 / lb",
            "emoji": "🍓",
            "tag": "Best Seller",
            "color": "#ff4d6d",
            "desc": "Sun-ripened, sweet & juicy strawberries straight from the farm."
        },
        {
            "name": "Mangoes",
            "price": "$2.49 / each",
            "emoji": "🥭",
            "tag": "Exotic",
            "color": "#f4a226",
            "desc": "Tropical Alphonso mangoes — rich, creamy, and irresistibly sweet."
        },
        {
            "name": "Blueberries",
            "price": "$4.99 / pint",
            "emoji": "🫐",
            "tag": "Antioxidant",
            "color": "#7c6af7",
            "desc": "Plump wild blueberries bursting with flavour and nutrition."
        },
        {
            "name": "Watermelon",
            "price": "$6.99 / each",
            "emoji": "🍉",
            "tag": "Seasonal",
            "color": "#2ec27e",
            "desc": "Cool, crisp whole watermelons — perfect for summer days."
        },
        {
            "name": "Pineapple",
            "price": "$3.49 / each",
            "emoji": "🍍",
            "tag": "Tropical",
            "color": "#e8a317",
            "desc": "Golden pineapples with a perfect sweet-tart balance."
        },
        {
            "name": "Cherries",
            "price": "$5.99 / lb",
            "emoji": "🍒",
            "tag": "Premium",
            "color": "#c0392b",
            "desc": "Hand-picked Bing cherries — dark, plump, and deeply sweet."
        },
    ]

    testimonials = [
        {
            "name": "Sarah M.",
            "avatar": "S",
            "text": "Freshest fruits I've ever tasted! The mangoes are absolutely divine. Will order again.",
            "stars": 5,
        },
        {
            "name": "James K.",
            "avatar": "J",
            "text": "Same-day delivery and the quality is unmatched. FruitHaven is now my go-to shop!",
            "stars": 5,
        },
        {
            "name": "Priya R.",
            "avatar": "P",
            "text": "Beautiful packaging, amazing quality. The strawberries were so fresh they lasted a week!",
            "stars": 5,
        },
    ]

    return render_template("index.html", fruits=fruits, testimonials=testimonials)


if __name__ == "__main__":
    app.run(debug=False)
