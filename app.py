from flask import Flask, request, jsonify

app = Flask(__name__)

# GET endpoint (runs automatically when polled)
@app.route('/get_data', methods=['GET'])
def get_data():
    # Returns a number or binary/decimal value back to Build Logic
    return "42"

# POST endpoint (runs when you trigger the POST button on the transmitter)
@app.route('/send_data', methods=['POST'])
def send_data():
    data = request.get_json(silent=True) or {}
    incoming_value = data.get("value", "")
    print("Received from Roblox:", incoming_value)
    
    # Example logic: send back 1 if something was received, or 0 if empty
    if incoming_value:
        return "1"
    return "0"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
