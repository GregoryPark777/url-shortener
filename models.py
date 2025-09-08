from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(500), nullable=False)
    short_id = db.Column(db.String(10), unique=True, nullable=False)
    visits = db.Column(db.Integer, default=0)
    last_accessed = db.Column(db.DateTime, default=None)

    def __init__(self, original_url, short_id):
        self.original_url = original_url
        self.short_id = short_id
