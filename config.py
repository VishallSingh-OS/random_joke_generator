import os

basedir = os.path.abspath(os.path.dirname(__file__))

# class Config:
#     SECRET_KEY = "supersecretkey"  # Replace this in production
#     SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(basedir, "jokes.db")
#     SQLALCHEMY_TRACK_MODIFICATIONS = False

class Config:
    SECRET_KEY = "supersecretkey"
    SQLALCHEMY_DATABASE_URI = "sqlite:///jokes.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
