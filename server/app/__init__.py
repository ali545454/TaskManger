from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy() 
migrate = Migrate()

def create_app():
    app = Flask(__name__)

    # db config
    app.config.from_object('app.config')
    db.init_app(app)
    migrate.init_app(app, db) # Link DB , App To Migtation

    import app.models.task 

    return app

