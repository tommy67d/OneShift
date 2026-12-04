from flask import Flask, g, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY='nur-fuer-die-entwicklung',
    SESSION_COOKIE_SAMESITE='Lax'
)

bootstrap = Bootstrap5(app)


from db import db
from translations import _

# in allen Templates verfügbat
app.jinja_env.globals['_'] = _


# Login und Rollen

@app.before_request
def load_user():
    g.user = None
    g.lang = 'de'


@app.route('/')
def index():
    return render_template('index.html')