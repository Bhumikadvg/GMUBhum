from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = "gmuclubsecret"
db_path = os.path.join(os.path.dirname(__file__), "database", "club.db")
os.makedirs(os.path.dirname(db_path), exist_ok=True)
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150))
    date = db.Column(db.String(50))
    description = db.Column(db.String(500))

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    category = db.Column(db.String(100))
    description = db.Column(db.String(500))
    code_snippet = db.Column(db.Text)

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    message = db.Column(db.String(500))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/events')
def events():
    all_events = Event.query.order_by(Event.id.desc()).all()
    return render_template('events.html', events=all_events)

@app.route('/projects')
def projects():
    all_projects = Project.query.order_by(Project.id.desc()).all()
    return render_template('projects.html', projects=all_projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        new_member = Member(name=name, email=email, message=message)
        db.session.add(new_member)
        db.session.commit()
        flash("Thanks! We'll be in touch soon.", "success")
        return redirect(url_for('home'))
    return render_template('contact.html')

@app.route('/interactive')
def interactive():
    return render_template('interactive.html')

@app.route('/newsletter', methods=['GET','POST'])
def newsletter():
    if request.method == 'POST':
        email = request.form.get('email')
        # In production: store in DB or send to mailing list. Here we flash a message.
        flash("Subscribed successfully!", "success")
        return redirect(url_for('home'))
    return render_template('newsletter.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)