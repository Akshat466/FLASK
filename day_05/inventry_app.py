from flask import Flask, render_template, request, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventory.db"
db = SQLAlchemy(app)

class Product(db.Model):
    pid = db.Column(db.Integer, primary_key = True)
    pname = db.Column(db.String(50), nullable = False)
    price = db.Column(db.Float(12,2), nullable = False)
    qty = db.Column(db.Integer, nullable = False)


@app.route("/")
def home():
    return "<p>Home</p>"

@app.get("/product/add")
def add_user():
    return render_template("productAdd.html")

@app.post("/product/add/submit")
def user_add_submit_action():
    pname = request.form.get('pname')
    price = request.form.get('price')
    qty = request.form.get('qty')

    if not pname or not price:
        return {"error": "Product name and price are required"}, 400

    product = Product()
    product.pname = pname
    product.price = float(price)
    product.qty = qty

    db.session.add(product)
    db.session.commit()

    return fetch_products()

@app.route("/product/show")
def fetch_products():
    products = Product.query.all()

    return render_template("productShow.html",products = products)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)   