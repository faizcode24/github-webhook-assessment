
from flask import Blueprint, request
from datetime import datetime
from pymongo import MongoClient

webhook_bp = Blueprint("webhook", __name__)
mongo = MongoClient("mongodb://localhost:27017/")
db = mongo.github_events

@webhook_bp.route("/webhook", methods=["POST"])
def github_webhook():
    payload = request.json
    event = request.headers.get("X-GitHub-Event")

    data = None

    if event == "push":
        data = {
            "action": "PUSH",
            "author": payload["pusher"]["name"],
            "to_branch": payload["ref"].split("/")[-1],
            "timestamp": payload["head_commit"]["timestamp"]
        }

    elif event == "pull_request":
        pr = payload["pull_request"]

        if payload["action"] == "opened":
            data = {
                "action": "PULL_REQUEST",
                "author": pr["user"]["login"],
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": pr["created_at"]
            }

        elif payload["action"] == "closed" and pr["merged"]:
            data = {
                "action": "MERGE",
                "author": pr["merged_by"]["login"],
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": pr["merged_at"]
            }

    if data:
        db.events.insert_one(data)

    return "", 200
