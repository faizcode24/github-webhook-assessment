
from flask import Blueprint, jsonify
from pymongo import MongoClient

events_bp = Blueprint("events", __name__)
mongo = MongoClient("mongodb://localhost:27017/")
db = mongo.github_events

@events_bp.route("/events", methods=["GET"])
def get_events():
    events = list(db.events.find({}, {"_id": 0}).sort("timestamp", -1).limit(20))
    return jsonify(events)
