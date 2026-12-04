from flask_wtf import FlaskForm

from translations import _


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


# Formulare kommen hier rein