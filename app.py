import time
import json
import urllib.request
from flask import Flask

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
            host = "api.coinbase" + ".com"
            path = "/v2/prices/BTC-USD/spot"
            url = f"https://{host}{path}"
            
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as res:
                data = json.loads(res.read().decode("utf-8"))
                price = int(float(data["data"]["amount"]))
                cached_price = str(price)
                last_updated = now
        except Exception as e:
            # Returns the exact error message if anything fails so you can see it immediately
            return f"Error: {e}"

    return cached_price

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
