from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify({
        "status": "Online",
        "message": "Halo Laila! API kamu sudah jalan di EC2 Private Subnet",
        "competition": "LKS Cloud Computing"
    })

# --- INI YANG BARU DITAMBAHIN ---
@app.route('/')
def index():
    return "Server is Healthy!", 200
# -------------------------------

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
