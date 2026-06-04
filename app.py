from flask import Flask, jsonify
from jokes import get_random_jokes

app = Flask(__name__)

@app.route('/api/jokes', methods=['GET'])
def jokes():
    """Return a JSON array of 3 random jokes."""
    try:
        selected = get_random_jokes(3)
        return jsonify(selected), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
