from flask import Flask, render_template, request
from agent import reason, find_product
from mcp_server import execute_action

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    
    if request.method == "POST":
        user_request = request.form["request"]
        product_name = reason(user_request)
        product = find_product(product_name)
        
        if product:
            result = execute_action(product)
        else:
            result = {
                "status": "blocked",
                "message": "No product found"
            }
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)