import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BOT_TOKEN = os.environ.get('BOT_TOKEN')

@app.route('/get_direct_link', methods=['GET'])
def get_direct_link():
    file_id = request.args.get('file_id')
    if not file_id:
        return jsonify({"error": "Missing file_id"}), 400
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getFile?file_id={file_id}"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        if data.get('ok'):
            file_path = data['result']['file_path']
            direct_link = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
            return jsonify({"direct_link": direct_link})
        else:
            return jsonify({"error": "Telegram API error"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/')
def home():
    return "Service is running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))