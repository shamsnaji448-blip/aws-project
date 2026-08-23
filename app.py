from flask import Flask, render_template, request

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "فستان الأميرة",
        "category": "فساتين",
        "price": "25,000 ريال",
        "icon": "👗",
        "description": "فستان أنيق للمناسبات والحفلات."
    },
    {
        "id": 2,
        "name": "فستان السهرة",
        "category": "فساتين",
        "price": "30,000 ريال",
        "icon": "👗",
        "description": "تصميم راقٍ ومميز للسهرات."
    },
    {
        "id": 3,
        "name": "فستان الزفاف",
        "category": "فساتين",
        "price": "50,000 ريال",
        "icon": "👰",
        "description": "فستان زفاف أنيق بتصميم فاخر."
    },
    {
        "id": 4,
        "name": "حذاء كلاسيكي",
        "category": "أحذية",
        "price": "12,000 ريال",
        "icon": "👠",
        "description": "حذاء أنيق مناسب للمناسبات."
    },
    {
        "id": 5,
        "name": "كعب فاخر",
        "category": "أحذية",
        "price": "15,000 ريال",
        "icon": "👠",
        "description": "تصميم أنيق لإكمال إطلالتك."
    },
    {
        "id": 6,
        "name": "طقم إكسسوارات",
        "category": "إكسسوارات",
        "price": "8,000 ريال",
        "icon": "💍",
        "description": "طقم أنيق من الإكسسوارات."
    },
    {
        "id": 7,
        "name": "حقيبة سهرة",
        "category": "حقائب",
        "price": "10,000 ريال",
        "icon": "👜",
        "description": "حقيبة صغيرة وأنيقة للمناسبات."
    },
    {
        "id": 8,
        "name": "تاج مناسبات",
        "category": "إكسسوارات",
        "price": "7,000 ريال",
        "icon": "👑",
        "description": "تاج مميز لإطلالة استثنائية."
    }
]


@app.route("/")
def home():
    return render_template("index.html", products=products)


@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name")
    phone = request.form.get("phone")
    product = request.form.get("product")
    date = request.form.get("date")
    size = request.form.get("size")

    return render_template(
        "confirmation.html",
        name=name,
        phone=phone,
        product=product,
        date=date,
        size=size
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
