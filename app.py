"""
app.py - Menu website for a coffee shop (for CUSTOMERS to look at).

Run:   pip install flask
       python app.py          then open http://127.0.0.1:5000

To change a price, a drink or a snack: edit menu.json and refresh the page.
To change the shop name or opening hours: edit the CAFE dictionary below.
"""
import json
import os

from flask import Flask, render_template

BASE = os.path.dirname(os.path.abspath(__file__))

CAFE = {
    "name": "Sivkheang Café",
    "tagline": "Coffee by the cup, and a little something to eat.",
    "hours": "Open every day, 7:00 am to 8:00 pm",
    "contact": "08948191",
    "location": "Phnom Penh"
}

app = Flask(__name__)


def find_photo(item_id):
    for ext in ("jpg", "jpeg", "png", "webp"):
        name = f"{item_id}.{ext}"
        if os.path.exists(os.path.join(BASE, "static", "images", name)):
            return name
    return None

def find_logo():
    for ext in ("png", "jpg", "jpeg", "webp", "svg"):
        name = f"logo.{ext}"
        if os.path.exists(os.path.join(BASE, "static", name)):
            return name
    return None

def load_menu():
    with open(os.path.join(BASE, "menu.json"), encoding="utf-8") as f:
        menu = json.load(f)
    for group in ("coffee", "snacks"):
        for item in menu[group]:
            item["photo"] = find_photo(item["id"])
    return menu

@app.route("/")
def home():
    return render_template("index.html", cafe=CAFE, menu=load_menu(), logo=find_logo())


if __name__ == "__main__":
    # reloader_type="stat" avoids the endless "Restarting with watchdog" loop on Windows
    app.run(debug=True, reloader_type="stat")
