from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///baits.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Bait(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(100), nullable=False)
    hooks = db.Column(db.String(100), nullable=False)
    short_desc = db.Column(db.Text, nullable=False)
    full_desc = db.Column(db.Text, nullable=False)

@app.route('/')
def index():
    baits = Bait.query.all()
    return render_template('index.html', baits=baits)

@app.route('/bait_detail')
def bait_detail():
    bait_id = request.args.get('id')
    bait = Bait.query.get_or_404(bait_id)
    return render_template('bait_detail.html', bait=bait)

@app.route('/admin')
def admin():
    baits = Bait.query.all()
    return render_template('admin.html', baits=baits)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
