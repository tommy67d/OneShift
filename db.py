import os
from datetime import date, datetime, time, timedelta

import click
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash
from app import app
from translations import _

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///oneshift.sqlite')

db = SQLAlchemy()
db.init_app(app)

WEEKDAYS = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']

STATUS_TEXT = {
    'requested': 'Angefragt',
    'confirmed': 'Bestätigt',
    'completed': 'Abgeschlossen',
    'rejected': 'Abgelehnt',
    'expired': 'Abgelaufen',
    'cancelled': 'Abgesagt',
}


def euro(amount):
    return f'{amount:.2f} €'.replace('.', ',')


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
    languages = db.Column(db.JSON, nullable=False, default=dict)  # z. B. {'Deutsch': 'Gut'}
    about = db.Column(db.Text)
    bookings = db.relationship('Booking', back_populates='student')

    # nur Unternehmen
    street = db.Column(db.String(200))
    postal_code = db.Column(db.String(5))
    district = db.Column(db.String(50))
    industry = db.Column(db.String(50))
    contact_person = db.Column(db.String(100))
    default_district = db.Column(db.String(50))
    default_wage = db.Column(db.Numeric(6, 2))
    shifts = db.relationship('Shift', back_populates='company', order_by='Shift.start')
    templates = db.relationship('ShiftTemplate', back_populates='company', order_by='ShiftTemplate.title')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    
    def get_reviews(self):
        reviews = []
        for booking in self.bookings:
            if booking.rating_of_student:
                reviews.append((booking.rating_of_student, booking.comment_of_student))
        for shift in self.shifts:
            for booking in shift.bookings:
                if booking.rating_of_company:
                    reviews.append((booking.rating_of_company, booking.comment_of_company))
        return reviews

    def rating_text(self):
        reviews = self.get_reviews()
        if not reviews:
            return _('Noch keine Bewertungen')
        stars = 0
        for rating, comment in reviews:
            stars += rating
        average = round(stars / len(reviews), 1)
        return f'★ {average} ({len(reviews)})'


class ShiftTemplate(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    company_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    activity = db.Column(db.String(50), nullable=False)
    district = db.Column(db.String(50), nullable=False)
    language = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False, default='')
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    hourly_wage = db.Column(db.Numeric(6, 2), nullable=False)
    positions = db.Column(db.Integer, nullable=False, default=1)
    company = db.relationship('User', back_populates='templates')

    def time_text(self):
        return self.start_time.strftime('%H:%M') + '–' + self.end_time.strftime('%H:%M')

    def wage_text(self):
        return euro(self.hourly_wage)

    
class Shift(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    company_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    activity = db.Column(db.String(50), nullable=False)
    district = db.Column(db.String(50), nullable=False)
    language = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False, default='')
    start = db.Column(db.DateTime, nullable=False)
    end = db.Column(db.DateTime, nullable=False)
    hourly_wage = db.Column(db.Numeric(6, 2), nullable=False)
    positions = db.Column(db.Integer, nullable=False, default=1)
    cancelled = db.Column(db.Boolean, nullable=False, default=False)
    saved_status = db.Column(db.String(20), nullable=False, default='open')
    company = db.relationship('User', back_populates='shifts')
    bookings = db.relationship('Booking', back_populates='shift')

    def count_bookings(self, status):
        count = 0
        for booking in self.bookings:
            if booking.status == status:
                count += 1
        return count

    def free_spots(self):
        return self.positions - self.count_bookings('confirmed')

    def hours(self):
        return (self.end - self.start).total_seconds() / 3600

    def date_text(self):
        return _(WEEKDAYS[self.start.weekday()]) + self.start.strftime(', %d.%m.%Y')

    def time_text(self):
        return self.start.strftime('%H:%M') + '–' + self.end.strftime('%H:%M')

    def wage_text(self):
        return euro(self.hourly_wage)

    def earnings_text(self):
        return euro(self.hours() * float(self.hourly_wage))

    def has_ended(self):
        return not self.cancelled and self.end <= datetime.now()

    def get_status(self):
        if self.cancelled or self.start <= datetime.now():
            return 'past'
        if self.free_spots() > 0:
            return 'open'
        return 'filled'


class Booking(db.Model):
    __table_args__ = (db.UniqueConstraint('shift_id', 'student_id'),)

    id = db.Column(db.Integer, primary_key=True, index=True)
    shift_id = db.Column(db.Integer, db.ForeignKey('shift.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    # requested, confirmed oder rejected
    status = db.Column(db.String(20), nullable=False, default='requested')
    hours_worked = db.Column(db.Numeric(4, 2))
    tip = db.Column(db.Numeric(6, 2))
    rating_of_student = db.Column(db.Integer)
    comment_of_student = db.Column(db.Text)
    rating_of_company = db.Column(db.Integer)
    comment_of_company = db.Column(db.Text)
    shift = db.relationship('Shift', back_populates='bookings')
    student = db.relationship('User', back_populates='bookings')

    def get_status(self):
        now = datetime.now()
        if self.shift.cancelled:
            return 'cancelled'
        if self.status == 'confirmed' and self.shift.end <= now:
            return 'completed'
        if self.status == 'requested' and self.shift.start <= now:
            return 'expired'
        return self.status

    def status_text(self):
        return _(STATUS_TEXT[self.get_status()])

    def can_cancel(self):
        if self.get_status() not in ['requested', 'confirmed']:
            return False
        return self.shift.start - datetime.now() >= timedelta(hours=24)

    def wage(self):
        return round(self.hours_worked * self.shift.hourly_wage, 2)

    def wage_text(self):
        return euro(self.wage())

    def total_text(self):
        return euro(self.wage() + (self.tip or 0))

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


# Passwort der Beispielkonten, nur zum lokalen Testen
SAMPLE_PASSWORD = 'oneshift-test'


@click.command('seed-db')
def seed_db():
    """Füllt eine leere Datenbank mit Beispieldaten."""
    with app.app_context():
        if db.session.execute(db.select(User)).first():
            print('Datenbank ist nicht leer.')
            return

        enrolled_until = date.today() + timedelta(days=365)
        lena = User(name='Lena M.', email='lena@beispiel.de', role='student', enrolled_until=enrolled_until,
                    languages={'Deutsch': 'Muttersprache', 'Englisch': 'Fließend'},
                    about='Erfahrung im Service und an der Kasse.')
        sara = User(name='Sara A.', email='sara@beispiel.de', role='student', enrolled_until=enrolled_until,
                    languages={'Englisch': 'Muttersprache'})
        cafe = User(name='Café Lindenblatt', email='cafe@beispiel.de', role='company', industry='Gastronomie',
                    postal_code='10997', district='Kreuzberg', default_district='Kreuzberg', default_wage=15)
        bar = User(name='Kulturbar Ost', email='bar@beispiel.de', role='company', industry='Gastronomie',
                   district='Neukölln')
        for user in [lena, sara, cafe, bar]:
            user.set_password(SAMPLE_PASSWORD)

        today = datetime.combine(date.today(), time(0))
        brunch = Shift(
            company=cafe, title='Service-Aushilfe Brunch', activity='Service', district='Kreuzberg',
            language='Deutsch', description='Gäste bedienen, Tische abräumen, Kasse.', hourly_wage=15, positions=2,
            start=today + timedelta(days=7, hours=9), end=today + timedelta(days=7, hours=15))
        konzert = Shift(
            company=bar, title='Barhilfe Konzertabend', activity='Bar', district='Neukölln',
            language='Englisch', description='Getränke ausgeben, Gläser spülen.', hourly_wage=15.5, positions=2,
            start=today + timedelta(days=7, hours=19), end=today + timedelta(days=8))
        kueche = Shift(
            company=cafe, title='Küchenhilfe Mittag', activity='Küche', district='Kreuzberg',
            language='Deutsch oder Englisch', description='Vorbereiten und spülen.', hourly_wage=14.75, positions=2,
            start=today + timedelta(days=10, hours=11), end=today + timedelta(days=10, hours=15))
        fruehstueck = Shift(
            company=cafe, title='Service Frühstück', activity='Service', district='Kreuzberg',
            language='Deutsch', description='Frühstück servieren.', hourly_wage=15, positions=1,
            start=today - timedelta(days=5) + timedelta(hours=8),
            end=today - timedelta(days=5) + timedelta(hours=14))
        vorlage = ShiftTemplate(
            company=cafe, title='Service Brunch', activity='Service', district='Kreuzberg', language='Deutsch',
            start_time=time(9), end_time=time(15), hourly_wage=15, positions=2)

        db.session.add_all([lena, sara, cafe, bar, brunch, konzert, kueche, fruehstueck, vorlage])
        db.session.add(Booking(shift=brunch, student=sara, status='confirmed'))
        db.session.add(Booking(shift=konzert, student=lena, status='requested'))
        db.session.add(Booking(shift=kueche, student=sara, status='requested'))
        db.session.add(Booking(shift=fruehstueck, student=lena, status='confirmed'))
        db.session.commit()
    print('Beispieldaten angelegt.')


app.cli.add_command(seed_db)
