from flask import Flask, request, jsonify

app = Flask(__name__)
pending = {}

@app.route("/get", methods=["GET"])
def get_payouts():
    return jsonify(pending)

@app.route("/add", methods=["POST"])
def add_payout():
    data = request.json
    username = data["username"]
    amount = data["amount"]
    pending[username] = amount
    return jsonify({"status": "added"})

@app.route("/complete", methods=["POST"])
def complete_payout():
    data = request.json
    username = data["username"]
    if username in pending:
        del pending[username]
    return jsonify({"status": "removed"})

@app.route("/")
def home():
    return "Server is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
