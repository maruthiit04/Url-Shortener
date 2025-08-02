from flask import Blueprint, request, jsonify, redirect
from app.service import shorten_url, get_url, get_stats

api_bp = Blueprint('api', __name__)

@api_bp.route("/api/shorten", methods=["POST"])
def shorten():
    data = request.get_json()
    url = data.get("url")
    result = shorten_url(url)
    return jsonify(result), 201 if result else ({"error": "Invalid URL"}, 400)

@api_bp.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    url = get_url(short_code)
    if url:
        return redirect(url)
    return jsonify({"error": "URL not found"}), 404

@api_bp.route("/api/stats/<short_code>", methods=["GET"])
def stats(short_code):
    stat = get_stats(short_code)
    if stat:
        return jsonify(stat)
    return jsonify({"error": "Short code not found"}), 404
