from flask import Flask, request, jsonify, render_template
from model import predict_news

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    news = data.get("text", "")

    result = predict_news(news)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)