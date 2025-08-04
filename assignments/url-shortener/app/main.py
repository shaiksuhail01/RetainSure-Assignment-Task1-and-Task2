from flask import Flask, request, jsonify, redirect
from app.models import save_url, get_url, increment_click, get_stats
from app.utils import generate_short_code, is_valid_url

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({"error": "Missing URL"}), 400

    original_url = data['url']
    if not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()
    save_url(short_code, original_url)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_url(short_code):
    url_data = get_url(short_code)
    if not url_data:
        return jsonify({"error": "Short code not found"}), 404

    increment_click(short_code)
    return redirect(url_data['url'])

@app.route('/api/stats/<short_code>', methods=['GET'])
def url_stats(short_code):
    stats = get_stats(short_code)
    if not stats:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": stats['url'],
        "clicks": stats['clicks'],
        "created_at": stats['created_at']
    })
