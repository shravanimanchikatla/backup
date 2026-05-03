from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        db.session.execute(text("ALTER TABLE user ADD COLUMN is_available BOOLEAN DEFAULT FALSE"))
        db.session.commit()
        print("Successfully added is_available column to user table.")
    except Exception as e:
        print(f"Column might already exist or error occurred: {e}")
