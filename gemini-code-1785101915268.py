from flask import Flask, request, jsonify
import sys

app = Flask(__name__)

# Memory-light buffer / logger endpoint
@app.route('/store', methods=['POST'])
def store_data():
    try:
        # Get JSON data sent to the backend
        data = request.get_json(force=True, silent=True)
        
        if data is None:
            return jsonify({"status": "error", "message": "Invalid or empty payload"}), 400
        
        # Log data directly to standard output (captured by Render logs, takes 0 MB disk)
        print(f"[STORED DATA]: {data}", file=sys.stdout, flush=True)
        
        # OPTIONAL: Forward to Firebase or External DB here to prevent holding data in RAM
        # example: db.child("logs").push(data)

        return jsonify({
            "status": "success",
            "message": "Data received and stored safely",
            "received": data
        }), 200

    except Exception as e:
        # Prevents server crash if bad data arrives
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/', methods=['GET'])
def health_check():
    return jsonify({"status": "online", "system": "AI Flow Backend"}), 200

if __name__ == '__main__':
    # Runs efficiently on local testing
    app.run(host='0.0.0.0', port=5000, debug=False)