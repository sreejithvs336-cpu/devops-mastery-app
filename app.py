from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to DevOps Mastery Challenge - Release 1.0.0!"


@app.route("/health")
def health():
    return jsonify({"status": "UP"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082)
  

@app.route("/about")
def about():
    return "DevOps Mastery Challenge - Python Application"


@app.route("/version")
def version():
    return "Application Version 1.0.0"
