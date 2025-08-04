from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired

class JokeForm(FlaskForm):
    content = TextAreaField("Enter Joke", validators=[DataRequired()])
    submit = SubmitField("Add Joke")
