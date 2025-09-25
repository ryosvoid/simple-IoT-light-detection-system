
from flask import Blueprint, jsonify, request, render_template
from datetime import datetime
from .sensor import get_light_level
from .database import insert_sensor_data, get_latest_readings
from .nlp import get_nlp_response

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("index.html")

@bp.route("/api/sensor", methods=["GET"])
def api_sensor():
    level, value = get_light_level()
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    insert_sensor_data(level, value, ts)

    return jsonify({
        "level": level,
        "value": value,
        "time": ts
    })

@bp.route("/api/history", methods=["GET"])
def api_history():
    history = get_latest_readings(20)
    return jsonify(history)

@bp.route("/api/nlp", methods=["POST"])
def api_nlp():
    user_msg = request.json.get("message", "")
    answer = get_nlp_response(user_msg)
    return jsonify({"answer": answer})
