from app import db

class Joke(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(50), nullable=True)  # e.g., 'manual' or 'api'

    def __repr__(self):
        return f"<Joke {self.id}>"
