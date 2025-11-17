from app import db
from datetime import datetime, timezone


class User(db.Model):
    __tablename__ = 'users'
    