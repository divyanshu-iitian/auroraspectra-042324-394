# main.py
from flask import Flask
from core.engine import setup_engine, init_database_connection
from config import Config

def create_app():
    """
    Creates and initializes a Flask application.
    
    Returns:
        Flask: The initialized Flask app instance.
    """
    app = Flask(__name__)
    app.config.from_object(Config)
    
    try:
        setup_engine(app)
        init_database_connection()
    except Exception as e:
        app.logger.error(f"Failed to initialize application: {e}")
        raise
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)