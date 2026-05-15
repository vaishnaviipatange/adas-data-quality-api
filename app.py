from flask import Flask
from config import Config
from models import db
from routes import sensor_bp


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Register blueprint
    app.register_blueprint(sensor_bp)

    # Create tables if not exist
    with app.app_context():
        db.create_all()
        print("✅ Database tables created!")

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)