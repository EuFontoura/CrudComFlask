from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Diet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lunch_name = db.Column(db.String(80), nullable=False)
    lunch_description = db.Column(db.String(255), nullable=False)
    lunch_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    is_on_diet = db.Column(db.Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "lunchName": self.lunchName,
            "lunchDescription": self.lunchDescription,
            "lunchDate": self.lunchDate.strftime("%d/%m/%Y %H:%M"),
            "lunchDiet": self.lunchDiet,
        }
    
with app.app_context():
    db.create_all()
