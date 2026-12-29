"""The small API of Aviz Mart."""

import os
import platform

from flask import Flask, jsonify

app = Flask(__name__)

# These three products are only here until the shop gets a real database in a later chapter
PRODUCTS = [
    {"id": 1, "name": "Masala tea", "price": 180},
    {"id": 2, "name": "Filter coffee", "price": 320},
    {"id": 3, "name": "Cashew nuts", "price": 450},
]


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/api/products")
def products():
    return jsonify(PRODUCTS)


@app.route("/api/info")
def info():
    return jsonify(
        version=os.getenv("APP_VERSION", "1.0.0"),
        commit=os.getenv("GIT_SHA", "local")[:7],
        python=platform.python_version(),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
