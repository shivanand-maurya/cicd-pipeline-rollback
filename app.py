import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(
        service="cicd-demo",
        message="CI/CD demo application is running",
        version=os.getenv("APP_VERSION", "dev"),
    )

@app.get("/health")
def health():
    return jsonify(status="ok"), 200

@app.get("/version")
def version():
    return jsonify(version=os.getenv("APP_VERSION", "dev"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
