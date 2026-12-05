from flask import g


EN = {
    'Abmelden': 'Log out',
    'Anmelden': 'Log in',
    'Registrieren': 'Sign up',
    'Konto erstellen': 'Create account',
    'Profil': 'Profile',
    'Profil gespeichert.': 'Profile saved.',
    'Speichern': 'Save',
    'Willkommen! Bitte vervollständige dein Profil.': 'Welcome! Please complete your profile.',
    'E-Mail': 'Email',
    'Passwort': 'Password',
    'Passwort (mindestens 8 Zeichen)': 'Password (at least 8 characters)',
    'Name': 'Name',
    'Telefon': 'Phone',
    'Buche einzelne Tage, wenn du Zeit hast. Ohne feste Wochenstunden und ohne Bindung.':
    'Book single days whenever you have time. No fixed weekly hours, no commitment.',
    'Für Studierende': 'For students',
    'Für Unternehmen': 'For companies',
    'Kurzfristige Schichten für Studierende.': 'Short-notice shifts for students.',
    'Menü': 'Menu',
    'Schreibe eine Schicht in unter einer Minute aus und finde kurzfristig Aushilfen.':
    'Post a shift in under a minute and find help at short notice.',
    'Willkommen bei OneShift': 'Welcome to OneShift',
    'Unternehmen': 'Company',
    'Firmenname': 'Company name',
    'Ansprechperson': 'Contact person',
    'Branche': 'Industry',
    'Bezirk': 'District',
    'PLZ': 'Postal code',
    'Straße und Hausnummer': 'Street and number',
    'Standard-Ort': 'Default location',
    'Standard-Stundenlohn (€)': 'Default hourly wage (€)',
    'Studierende/r': 'Student',
    'Immatrikuliert bis': 'Enrolled until',
    'Ich bin': 'I am a',
    'Über mich': 'About me',
    'Bitte fülle dieses Feld aus.': 'Please fill in this field.',
    'Bitte gib eine gültige E-Mail ein.': 'Please enter a valid email.',
    'Bitte melde dich an.': 'Please log in.',
    'E-Mail oder Passwort ist falsch.': 'Wrong email or password.',
    'Diese E-Mail ist bereits registriert.': 'This email is already registered.',
    'Die PLZ hat fünf Ziffern.': 'The postal code has five digits.',
    'Der Lohn liegt unter dem Mindestlohn.': 'The wage is below the minimum wage.',
    'Bitte wählen': 'Please choose',
    'Keine': 'None',
    'Sonstiges': 'Other',
    'Mo': 'Mon',
    'Di': 'Tue',
    'Mi': 'Wed',
    'Do': 'Thu',
    'Fr': 'Fri',
    'Sa': 'Sat',
    'So': 'Sun',
}


def _(text):
    if g.lang == 'en':
        return EN.get(text, text)
    return text