from flask import Flask, render_template, request
from model import forecast_sales

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        months = int(request.form["months"])
        prediction = forecast_sales(months)
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
