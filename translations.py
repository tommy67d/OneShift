
from flask import g

# Deutsch -> Englisch
EN = {
    'Abmelden': 'Log out',
    'Anmelden': 'Log in',
    'Ansprechperson': 'Contact person',
    'Bezirk': 'District',
    'Bitte fülle dieses Feld aus.': 'Please fill in this field.',
    'Bitte gib eine gültige E-Mail ein.': 'Please enter a valid email.',
    'Bitte melde dich an.': 'Please log in.',
    'Bitte wählen': 'Please choose',
    'Branche': 'Industry',
    'Buche einzelne Tage, wenn du Zeit hast. Ohne feste Wochenstunden und ohne Bindung.':
        'Book single days whenever you have time. No fixed weekly hours, no commitment.',
    'Catering': 'Catering',
    'Der Lohn liegt unter dem Mindestlohn.': 'The wage is below the minimum wage.',
    'Deutsch': 'German',
    'Die PLZ hat fünf Ziffern.': 'The postal code has five digits.',
    'Diese E-Mail ist bereits registriert.': 'This email is already registered.',
    'E-Mail': 'Email',
    'E-Mail oder Passwort ist falsch.': 'Wrong email or password.',
    'Englisch': 'English',
    'Event': 'Events',
    'Firmenname': 'Company name',
    'Fließend': 'Fluent',
    'Für Studierende': 'For students',
    'Für Unternehmen': 'For companies',
    'Gastronomie': 'Gastronomy',
    'Grundkenntnisse': 'Basic',
    'Gut': 'Good',
    'Hotel': 'Hotel',
    'Ich bin': 'I am a',
    'Immatrikuliert bis': 'Enrolled until',
    'Keine': 'None',
    'Konto erstellen': 'Create account',
    'Kurzfristige Schichten für Studierende.': 'Short-notice shifts for students.',
    'Menü': 'Menu',
    'Muttersprache': 'Native',
    'Name': 'Name',
    'PLZ': 'Postal code',
    'Passwort': 'Password',
    'Passwort (mindestens 8 Zeichen)': 'Password (at least 8 characters)',
    'Profil': 'Profile',
    'Profil gespeichert.': 'Profile saved.',
    'Registrieren': 'Sign up',
    'Schreibe eine Schicht in unter einer Minute aus und finde kurzfristig Aushilfen.':
        'Post a shift in under a minute and find help at short notice.',
    'Sonstiges': 'Other',
    'Speichern': 'Save',
    'Standard-Ort': 'Default location',
    'Standard-Stundenlohn (€)': 'Default hourly wage (€)',
    'Straße und Hausnummer': 'Street and number',
    'Studierende/r': 'Student',
    'Telefon': 'Phone',
    'Unternehmen': 'Company',
    'Willkommen bei OneShift': 'Welcome to OneShift',
    'Willkommen! Bitte vervollständige dein Profil.': 'Welcome! Please complete your profile.',
    'Über mich': 'About me',
}


def _(text):
    if g.lang == 'en':
        return EN.get(text, text)
    return text

