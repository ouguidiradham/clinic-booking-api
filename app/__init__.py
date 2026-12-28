from flask import jsonify, Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app
