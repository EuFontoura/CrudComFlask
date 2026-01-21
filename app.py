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
            "lunch_name": self.lunch_name,
            "lunch_description": self.lunch_description,
            "lunch_date": self.lunch_date.strftime("%d/%m/%Y %H:%M"),
            "is_on_diet": self.is_on_diet,
        }
    
with app.app_context():
    db.create_all()


@app.route("/lunch", methods=["POST"])
def create_lunch():
    data = request.json

    diet = Diet(
        lunch_name=data["lunch_name"],
        lunch_description=data.get("lunch_description"),
        is_on_diet=data.get("is_on_diet", True)
    )

    db.session.add(diet)
    db.session.commit()

    return jsonify(diet.to_dict()), 201

@app.route("/lunch", methods=["GET"])
def get_lunchs():
    lunches = Diet.query.all()
    return jsonify([lunch.to_dict() for lunch in lunches])

@app.route("/lunch/<int:id>", methods=["GET"])
def get_item(id):
    lunch = Diet.query.get_or_404(id)
    return jsonify(lunch.to_dict())

@app.route("/lunch/<int:id>", methods=["PUT"])
def update_lunch(id):
    lunch = Diet.query.get_or_404(id)
    data = request.json

    lunch.lunch_name = data.get("lunch_name", lunch.lunch_name)
    lunch.lunch_description = data.get("lunch_description", lunch.lunch_description)
    lunch.is_on_diet = data.get("is_on_diet", lunch.is_on_diet)

    db.session.commit()

    return jsonify(lunch.to_dict())

@app.route("/lunch/<int:id>", methods=["DELETE"])
def delete_lunch(id):
    lunch = Diet.query.get_or_404(id)

    db.session.delete(lunch)
    db.session.commit()

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
