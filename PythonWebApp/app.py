from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Python CI/CD POC - version2"

@app.route("/health")
def health():
    return jsonify(status="Healthy")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050)
