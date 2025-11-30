from flask import Flask
from application.database import db
from application.config import LocalDevelopmentConfig
from application.models import User, Role
from flask_security import SQLAlchemyUserDatastore, Security
from flask_security.utils import hash_password

def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    datastore=SQLAlchemyUserDatastore(db, User, Role)
    app.security=Security(app, datastore)
    app.app_context().push()
    return app

app = create_app()

with app.app_context():
    db.create_all()
    app.security.datastore.find_or_create_role(name='admin', description='Super User of the app')
    app.security.datastore.find_or_create_role(name='user', description=' User of the app')
    db.session.commit()
    if not app.security.datastore.find_user(email="user0@admin.com"):
        app.security.datastore.create_user(email = "user0@admin.com",username ="admin0",password= hash_password("1234"), roles=['admin'])
    
    if not app.security.datastore.find_user(email="user0@user.com"):
        app.security.datastore.create_user(email = "user0@user.com",username ="User0",password= hash_password("1234"), roles=['user'])
    db.session.commit()

from application.routes import *

if __name__ == "__main__":
    app.run()