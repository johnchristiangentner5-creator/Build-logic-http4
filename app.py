import time
from flask import Flask
import requests

app = Flask(__name__)

# Simple cache so CoinGecko doesn't rate-limit your server
cached_price = "0"
last_updated = 0

@app.route('/', methods=['GET', 'POST'])
@app.route('/get_data', methods=['GET', 'POST'])
def get_btc():
    global cached_price, last_updated
    now = time.time()

    # Only fetch a fresh price from CoinGecko every 15 seconds
    if now - last_updated > 15 or cached_price == "0":
        try:
            url = "https://coingecko.com"
            response = requests.get(url, timeout=5)
            data = response.json()
            price = int(data["bitcoin"]["usd"])
            cached_price = str(price)
            last_updated = now
        except Exception as e:
            print("Error fetching BTC:", e)

    return cached_price

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
