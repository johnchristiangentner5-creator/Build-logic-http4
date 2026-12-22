import time
import json
import urllib.request
from flask import Flask, jsonify

app = Flask(__name__)

cached_price = 0
last_updated = 0
packet_index = 0

@app.route('/', methods=['GET', 'POST'])
@app.route('/get_data', methods=['GET', 'POST'])
def get_btc():
    global cached_price, last_updated, packet_index
    now = time.time()

    if now - last_updated > 15 or cached_price == 0:
        try:
            host = "api.coinbase" + ".com"
            path = "/v2/prices/BTC-USD/spot"
            url = f"https://{host}{path}"
            
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as res:
                data = json.loads(res.read().decode("utf-8"))
                cached_price = int(float(data["data"]["amount"]))
                last_updated = now
        except Exception as e:
            if cached_price == 0:
                return jsonify({"value": "00000000", "error": str(e)})

    # Convert exact price into a 24-bit binary string (3 bytes of 8 bits)
    full_24bit = format(cached_price, '024b')
    
    # Split into three 8-bit chunks: [High Byte, Middle Byte, Low Byte]
    packets = [
        full_24bit[0:8],   # Bits 23-16 (Most Significant)
        full_24bit[8:16],  # Bits 15-8  (Middle)
        full_24bit[16:24]  # Bits 7-0   (Least Significant)
    ]

    # Pick the current 8-bit packet and advance to the next one
    response_packet = packets[packet_index]
    packet_index = (packet_index + 1) % 3

    return jsonify({"value": response_packet})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
