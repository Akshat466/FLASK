from flask import Flask,jsonify,request
app= Flask(__name__)

products={
    "product":[{"item_id": 101,"name":"laptop","price":200000},
               {"item_id": 102,"name":"mobile","price":10000}]
}


@app.route("/product")
def show_product():
    return jsonify(products)

@app.route("/products/add", methods=["POST"])
def add_product():
    pid = 100 + (len(products["products"])+1)
    pname = request.args.get("pname")
    price = request.args.get("price")

    new_product={"item_id":pid,"name":(pname),"price":(price)}


    return jsonify({
        "":200,
        "status":"success",
        "product": new_product,
        "message":"product added successfully"
    })

@app.route("/products/<int : pid>")
def product_by_id(id):
    pid = id

    products_list = products["products"]
    for product in products:
        if products.get("item_id") == id:
            return jsonify({
                "code":200,
                "product":product,
                "message":"success"
            })

    return jsonify({
        "code":400,
        "message":"product not found"
    })    



if __name__ =="__main__":
    app.run(debug=True)