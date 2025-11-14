from flask import Flask, jsonify

import utils.transport
import utils.session
app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000)