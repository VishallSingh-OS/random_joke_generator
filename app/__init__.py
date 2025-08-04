from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from config import Config
import os

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '../templates'))

app.config.from_object(Config)
db = SQLAlchemy(app)
csrf = CSRFProtect(app)

from app import routes, models, forms
