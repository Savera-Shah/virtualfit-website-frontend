from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)


# LOAD PRODUCTS
def load_products():

    path = os.path.join("static", "inventory", "metadata.json")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    products = []

    for item in data:

        folder = item["folder"]

        image_path = f"inventory/{folder}/{item['filename']}"

        products.append({
            "id": item.get("id", 0),
            "name": item.get("name", "Dress"),
            "price": item.get("price", 2000),
            "image": image_path,
            "category": item["gender"].lower(),
            "style": item.get("style", "Fashion Wear"),
            "description": f"{item.get('style', 'Fashion')} Dress"
        })

    return products


products = load_products()


# HOME
@app.route("/")
def home():
    return render_template("index.html", products=products)


# ABOUT
@app.route("/about_page")
def about():
    return render_template("about.html")


# GALLERY
@app.route("/gallery_page")
def gallery():

    category = request.args.get("type")

    if category:
        category = category.lower()
        filtered = [p for p in products if p["category"] == category]
    else:
        filtered = products

    return render_template(
        "gallery.html",
        products=filtered,
        category=category
    )


# PRODUCT PAGE
@app.route("/product")
def product():

    img = request.args.get("img")
    name = request.args.get("name")
    price = request.args.get("price")
    desc = request.args.get("desc")

    return render_template(
        "product.html",
        img=img,
        name=name,
        price=price,
        desc=desc
    )


# # TRYON
# @app.route("/tryon")
# def tryon():

#     img = request.args.get("img")

#     return render_template(
#         "tryon.html",
#         img=img
#     )

@app.route("/tryon")
def tryon():

    img = request.args.get("img")

    # FUTURE AI RECOMMENDATIONS
    recommended = products[:5]

    return render_template(
        "tryon.html",
        img=img,
        recommended=recommended
    )

if __name__ == "__main__":
    app.run(debug=True)