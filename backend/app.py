from flask import Flask
from flask_cors import CORS
from config import Config
from models import db
from routes.auth_routes import auth_bp
from routes.feedback_routes import feedback_bp
from routes.admin_routes import admin_bp



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(feedback_bp, url_prefix="/feedback")
    app.register_blueprint(admin_bp, url_prefix="/admin")



    with app.app_context():
        db.create_all()

    return app

app = create_app()

print(app.url_map)


if __name__ == "__main__":
    app.run(debug=True)
