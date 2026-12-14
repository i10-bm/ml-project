from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "ML Prediction Service Running"})

@app.route("/predict", methods=["POST"])
def predict():
 HEAD
    return jsonify({"prediction": "low_risk", "version": "2.0"})

    return jsonify({"prediction": "low_risk", "version": "1.1"})
 main

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
