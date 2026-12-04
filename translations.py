from flask import g


EN = {
    'Buche einzelne Tage, wenn du Zeit hast. Ohne feste Wochenstunden und ohne Bindung.':
        'Book single days whenever you have time. No fixed weekly hours, no commitment.',
    'Für Studierende': 'For students',
    'Für Unternehmen': 'For companies',
    'Kurzfristige Schichten für Studierende.': 'Short-notice shifts for students.',
    'Menü': 'Menu',
    'Schreibe eine Schicht in unter einer Minute aus und finde kurzfristig Aushilfen.':
        'Post a shift in under a minute and find help at short notice.',
    'Willkommen bei OneShift': 'Welcome to OneShift',
}


def _(text):
    if g.lang == 'en':
        return EN.get(text, text)
    return text