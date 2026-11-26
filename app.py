import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": os.getenv("APP_VERSION", "1.0.0")}), 200

@app.route("/")
def index():
    return jsonify({"message": "Hello from Fedora DevOps lab!"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
    
