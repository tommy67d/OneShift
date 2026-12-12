from datetime import date, datetime
from decimal import Decimal
from tabnanny import check

from flask_wtf import FlaskForm
from wtforms.fields import (DateField, DecimalField, EmailField, PasswordField, RadioField, SelectField,
                            StringField, TextAreaField, BooleanField, IntegerField, TimeField)
from wtforms.validators import InputRequired, Length, NumberRange, Optional, Regexp, ValidationError

from translations import _

ACTIVITIES = ['Service', 'Bar', 'Küche', 'Garderobe', 'Einlass', 'Auf- und Abbau', 'Sonstiges']
DISTRICTS = ['Charlottenburg', 'Friedrichshain', 'Hellersdorf', 'Hohenschönhausen', 'Köpenick', 'Kreuzberg',
             'Lichtenberg', 'Marzahn', 'Mitte', 'Neukölln', 'Pankow', 'Prenzlauer Berg', 'Reinickendorf',
             'Schöneberg', 'Spandau', 'Steglitz', 'Tempelhof', 'Tiergarten', 'Treptow', 'Wedding', 'Weißensee',
             'Wilmersdorf', 'Zehlendorf']

INDUSTRIES = ['Gastronomie', 'Event', 'Hotel', 'Catering', 'Sonstiges']
LEVELS = ['Grundkenntnisse', 'Gut', 'Fließend', 'Muttersprache']
LANGUAGES = ['Deutsch', 'Englisch', 'Deutsch oder Englisch']

not_blank = Regexp(r'.*\S', message='Bitte fülle dieses Feld aus.')


def make_choices(first, values):
    return [('', first)] + [(value, value) for value in values]


def min_wage(day):
    if day >= date(2027, 1, 1):
        return Decimal('14.60')
    return Decimal('13.90')


def check_wage(wage, day):
    if wage is None or wage.is_nan():
        return
    if wage < min_wage(day):
        raise ValidationError('Der Lohn liegt unter dem Mindestlohn.')


class BaseForm(FlaskForm):
    # übersetzt Beschriftungen, Auswahl und Fehlermeldungen
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self:
            field.label.text = _(field.label.text)
            if field.type in ['SelectField', 'RadioField']:
                field.choices = [(value, _(label)) for value, label in field.choices]

    def validate(self, **kwargs):
        valid = super().validate(**kwargs)
        for field in self:
            field.errors = [_(error) for error in field.errors]
        return valid


class LoginForm(BaseForm):
    email = EmailField('E-Mail', validators=[InputRequired()])
    password = PasswordField('Passwort', validators=[InputRequired()])


class RegisterForm(BaseForm):
    role = RadioField('Ich bin', default='student', choices=[
        ('student', 'Studierende/r'), ('company', 'Unternehmen')])
    name = StringField('Name', validators=[InputRequired(), Length(min=2, max=100), not_blank])
    email = EmailField('E-Mail', validators=[InputRequired(), Length(max=200),
        Regexp(r'^\s*[^@\s]+@[^@\s]+\.[^@\s]+\s*$', message='Bitte gib eine gültige E-Mail ein.')])
    password = PasswordField('Passwort (mindestens 8 Zeichen)', validators=[
        InputRequired(), Length(min=8, max=128)])


class StudentProfileForm(BaseForm):
    name = StringField('Name', validators=[InputRequired(), Length(max=100), not_blank])
    phone = StringField('Telefon', validators=[Length(max=50)])
    enrolled_until = DateField('Immatrikuliert bis', validators=[Optional()])
    german = SelectField('Deutsch', choices=make_choices('Keine', LEVELS))
    english = SelectField('Englisch', choices=make_choices('Keine', LEVELS))
    about = TextAreaField('Über mich', validators=[Length(max=1000)])


class CompanyProfileForm(BaseForm):
    name = StringField('Firmenname', validators=[InputRequired(), Length(max=100), not_blank])
    street = StringField('Straße und Hausnummer', validators=[Length(max=200)])
    postal_code = StringField('PLZ', validators=[
        Optional(), Regexp(r'^\d{5}$', message='Die PLZ hat fünf Ziffern.')])
    district = SelectField('Bezirk', choices=make_choices('Bitte wählen', DISTRICTS))
    industry = SelectField('Branche', choices=make_choices('Bitte wählen', INDUSTRIES))
    contact_person = StringField('Ansprechperson', validators=[Length(max=100)])
    phone = StringField('Telefon', validators=[Length(max=50)])
    default_district = SelectField('Standard-Ort', choices=make_choices('Bitte wählen', DISTRICTS))
    default_wage = DecimalField('Standard-Stundenlohn (€)', validators=[Optional(), NumberRange(max=1000)])

    def validate_default_wage(self, field):
        check_wage(field.data, date.today())


class ShiftTemplateForm(BaseForm):
    title = StringField('Titel', validators=[InputRequired(), Length(max=100), not_blank])
    activity = SelectField(
        'Tätigkeit', choices=make_choices('Bitte wählen', ACTIVITIES), validators=[InputRequired()])
    start_time = TimeField('Von', validators=[InputRequired()])
    end_time = TimeField('Bis', validators=[InputRequired()])
    district = SelectField(
        'Ort / Bezirk', choices=make_choices('Bitte wählen', DISTRICTS), validators=[InputRequired()])
    hourly_wage = DecimalField('Stundenlohn (€)', validators=[InputRequired(), NumberRange(max=1000)])
    positions = IntegerField('Benötigte Personen', default=1, validators=[
        InputRequired(), NumberRange(min=1, max=100)])
    language = SelectField('Benötigte Sprache', choices=[(value, value) for value in LANGUAGES])
    description = TextAreaField('Beschreibung (optional)', default='', validators=[Length(max=2000)])

    def validate_end_time(self, field):
        if field.data and field.data == self.start_time.data:
            raise ValidationError('Beginn und Ende dürfen nicht gleich sein.')

    def validate_hourly_wage(self, field):
        check_wage(field.data, date.today())

        
class ShiftForm(ShiftTemplateForm): 
    date = DateField('Datum', validators=[InputRequired()])
    save_template = BooleanField('Auch als Vorlage speichern') 

    def validate_date(self, field):  
        if field.data and self.start_time.data:
            if datetime.combine(field.data, self.start_time.data) <= datetime.now():  
                raise ValidationError('Der Beginn liegt in der Vergangenheit.')  
    def validate_hourly_wage(self, field): 
        check_wage(field.data, self.date.data or date.today())  

class HoursForm(BaseForm):
    hours_worked = DecimalField('Stunden', validators=[InputRequired(), NumberRange(min=0, max=24)])


class RatingForm(BaseForm):
    rating = SelectField('Bewertung', validators=[InputRequired()], choices=[
        ('', 'Bitte wählen'), ('5', '★★★★★'), ('4', '★★★★'), ('3', '★★★'), ('2', '★★'), ('1', '★')])
    comment = TextAreaField('Kommentar (optional)', validators=[Length(max=1000)])


class TipForm(BaseForm):
    tip = DecimalField('Trinkgeld', validators=[Optional(), NumberRange(min=0, max=1000)])
    
class ShiftFilterForm(BaseForm):
    class Meta:
        csrf = False

    date = DateField('Datum', validators=[Optional()])
    district = SelectField('Bezirk', default='', choices=make_choices('Alle Bezirke', DISTRICTS))
    activity = SelectField('Tätigkeit', default='', choices=make_choices('Alle', ACTIVITIES))
    min_wage = DecimalField('Lohn ab (€/h)', validators=[Optional(), NumberRange(min=0, max=1000)])
    language = SelectField('Sprache', default='', choices=make_choices('Alle', ['Deutsch', 'Englisch']))


#### nix ändern hier!!!! 