"""
app.py - Bitcoin Price Tracker (Backend)
Task: ดี D - เขียน Backend ดึงราคา Bitcoin จาก Binance API
"""

import requests
from flask import Flask, jsonify, render_template

app = Flask(__name__)

BINANCE_API_URL = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"


def get_btc_price():
    """ดึงราคา Bitcoin ล่าสุดจาก Binance API"""
    try:
        response = requests.get(BINANCE_API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return {
            "symbol": data["symbol"],
            "price": float(data["price"]),
            "status": "success"
        }
    except requests.RequestException as e:
        return {
            "symbol": "BTCUSDT",
            "price": None,
            "status": "error",
            "error": str(e)
        }


@app.route("/")
def index():
    """หน้าแสดงผลราคา Bitcoin"""
    return render_template("index.html")


@app.route("/api/btc-price")
def api_btc_price():
    """API endpoint สำหรับดึงราคา Bitcoin"""
    return jsonify(get_btc_price())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
