
from flask import Flask, render_template
from flask_pymongo import PyMongo
from routes.webhook import webhook_bp
from routes.events import events_bp

app = Flask(__name__)
app.config.from_object("config")

mongo = PyMongo(app)

app.register_blueprint(webhook_bp)
app.register_blueprint(events_bp)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
