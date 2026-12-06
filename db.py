import os
from datetime import datetime

import click
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash
from app import app
from translations import _

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///oneshift.sqlite')

db = SQLAlchemy()
db.init_app(app)

WEEKDAYS = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']


def euro(amount):
    return f'{amount:.2f} €'.replace('.', ',')

# Modelle kommen hier rein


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