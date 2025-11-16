# app /modles / task.py 
from app import db
from datetime import datetime, timezone



class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer,primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    completed = db.Column(db.Boolean, default=False)
