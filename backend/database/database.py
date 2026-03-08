from flask_sqlalchemy import SQLAlchemy

# Initialize Flask-SQLAlchemy
db = SQLAlchemy()

# Function to initialize database schema (equivalent to Base.metadata.create_all)
def init_db_schema(app):
    with app.app_context():
        # This is the Flask-SQLAlchemy way of doing Base.metadata.create_all(bind=engine)
        db.create_all()