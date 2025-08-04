from flask import render_template, redirect, url_for, flash
from app import app, db
from app.forms import JokeForm
from app.models import Joke

@app.route("/add", methods=["GET", "POST"])
def add_joke():
    form = JokeForm()
    if form.validate_on_submit():
        new_joke = Joke(content=form.content.data, source="manual")
        db.session.add(new_joke)
        db.session.commit()
        flash("Joke added successfully!")
        return redirect(url_for("add_joke"))
    return render_template("add_joke.html", form=form)

from flask import render_template
from app.models import Joke

@app.route("/jokes")
def view_jokes():
    jokes = Joke.query.filter_by(source="manual").all()
    return render_template("views_jokes.html", jokes=jokes)


import random
from flask import render_template
from app.models import Joke

@app.route("/")
@app.route("/random")
def random_joke():
    jokes = Joke.query.all()
    if jokes:
        joke = random.choice(jokes)
        return render_template("random_joke.html", joke=joke)
    return render_template("random_joke.html", joke=None)


import requests
from flask import render_template

@app.route("/api-jokes")
def joke_from_api():
    try:
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        if response.status_code == 200:
            data = response.json()
            joke = f"{data.get('setup')} {data.get('punchline')}"
        else:
            joke = "Failed to fetch joke from API."
    except:
        joke = "Error occurred while calling API."
    
    return render_template("api_joke.html", joke=joke)
