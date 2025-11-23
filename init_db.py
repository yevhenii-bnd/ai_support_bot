from app import create_app
from app.extensions import db

# Create Flask application instance
app = create_app()

# Create database tables inside application context
with app.app_context():
    db.create_all()
    print("Database created successfully!")
