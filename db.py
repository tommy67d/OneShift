import os

import click
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash
from app import app

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///oneshift.sqlite')

db = SQLAlchemy()
db.init_app(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    email = db.Column(db.String(200), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # student oder company
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(50))
    lang = db.Column(db.String(2), nullable=False, default='de')

    # nur Studierende
    enrolled_until = db.Column(db.Date)
    languages = db.Column(db.JSON, nullable=False, default=dict)
    about = db.Column(db.Text)

    # nur Unternehmen
    street = db.Column(db.String(200))
    postal_code = db.Column(db.String(5))
    district = db.Column(db.String(50))
    industry = db.Column(db.String(50))
    contact_person = db.Column(db.String(100))
    default_district = db.Column(db.String(50))
    default_wage = db.Column(db.Numeric(6, 2))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    industry = db.Column(db.String(120))

# weitere Modelle kommen hier rein


with app.app_context():
    db.create_all()


@click.command('init-db')
def init_db():
    """Löscht alle Tabellen und legt sie neu an."""
    with app.app_context():
        db.drop_all()
        db.create_all()
    print('Datenbank angelegt.')


app.cli.add_command(init_db)