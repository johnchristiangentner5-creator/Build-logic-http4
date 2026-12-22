import time
from flask import Flask
import requests

app = Flask(__name__)

cached_price = "0"
last_updated = 0

@app.route('/', methods=['GET', 'POST'])
@app.route('/get_data', methods=['GET', 'POST'])
def get_btc():
    global cached_price, last_updated
    now = time.time()

    if now - last_updated > 15 or cached_price == "0":
        try:
            # Coinbase public spot price endpoint (reliable on Render)
            api_url = "https://api." + "https://coinbase.com"
            response = requests.get(api_url, timeout=5)
            data = response.json()
            
            # Converts string like "95420.50" -> float -> whole integer -> "95420"
            price = int(float(data["data"]["amount"]))
            cached_price = str(price)
            last_updated = now
        except Exception as e:
            print("Error fetching BTC:", e)

    return cached_price

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
