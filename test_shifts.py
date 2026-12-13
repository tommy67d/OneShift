"""Ausführen mit: python -m unittest"""
import os
os.environ['DATABASE_URL'] = 'sqlite:///:memory:'

import glob
import re
import unittest
from datetime import date, datetime, timedelta
from decimal import Decimal

from werkzeug.security import generate_password_hash

import forms
from app import app
from db import STATUS_TEXT, WEEKDAYS, Booking, Shift, ShiftTemplate, User, db
from translations import EN

app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)

HASH = generate_password_hash('geheim-123')  # einmal, weil absichtlich langsam


class BaseTest(unittest.TestCase):
    def setUp(self):
        self.ctx = app.app_context()
        self.ctx.push()
        self.addCleanup(self.ctx.pop)
        if db.engine.url.database != ':memory:' or db.engine.url.get_backend_name() != 'sqlite':
            raise RuntimeError('Tests benötigen eine SQLite-Datenbank im Arbeitsspeicher.')
        db.drop_all()
        db.create_all()
        self.student = self.user('lena', 'student', enrolled_until=date.today() + timedelta(days=365))
        self.other = self.user('sara', 'student', enrolled_until=date.today() + timedelta(days=365))
        self.company = self.user('cafe', 'company')
        self.rival = self.user('bar', 'company')
        self.login(self.student)

    def tearDown(self):
        db.session.remove()

    def user(self, name, role, **kw):
        u = User(name=name, email=f'{name}@beispiel.de', role=role, password_hash=HASH, **kw)
        db.session.add(u)
        db.session.commit()
        return u

    def login(self, user):
        self.client = app.test_client()
        with self.client.session_transaction() as s:
            s['user_id'] = user.id

    def shift(self, in_hours=100, hours=6, **kw):
        start = datetime.now() + timedelta(hours=in_hours)
        values = dict(company_id=self.company.id, title='Brunch', activity='Service', district='Mitte',
                      language='Deutsch', hourly_wage=Decimal('15.00'), positions=1,
                      start=start, end=start + timedelta(hours=hours))
        s = Shift(**(values | kw))
        db.session.add(s)
        db.session.commit()
        return s

    def booking(self, shift, student=None, status='requested', **kw):
        b = Booking(shift_id=shift.id, student_id=(student or self.student).id, status=status, **kw)
        db.session.add(b)
        db.session.commit()
        return b

    def html(self, url, **args):
        return self.client.get(url, query_string=args).get_data(as_text=True)

    def total(self, model):
        return db.session.scalar(db.select(db.func.count()).select_from(model))

    def reload(self, obj):
        db.session.expire_all()
        return db.session.get(type(obj), obj.id)


class StudentTest(BaseTest):
    def book(self, shift):
        self.client.post(f'/shifts/{shift.id}/book')
        return self.count(shift)

    def count(self, shift):
        return db.session.scalar(db.select(db.func.count(Booking.id)).where(
            Booking.shift_id == shift.id, Booking.student_id == self.student.id))

    def test_feed_shows_only_open_future_shifts(self):
        self.shift(title='OFFEN')
        self.shift(title='VORBEI', in_hours=-10)
        self.shift(title='ABGESAGT', cancelled=True)
        self.booking(self.shift(title='VOLL'), self.other, 'confirmed')
        self.booking(self.shift(title='NUR-ANGEFRAGT'), self.other)
        html = self.html('/shifts')
        for title in ('OFFEN', 'NUR-ANGEFRAGT'):
            self.assertIn(title, html)
        for title in ('VORBEI', 'ABGESAGT', 'VOLL'):
            self.assertNotIn(title, html)

    def test_filters(self):
        a = self.shift(title='AAA', language='Deutsch oder Englisch', district='Mitte', activity='Bar')
        self.shift(title='BBB', in_hours=200, district='Kreuzberg', hourly_wage=Decimal('14.10'))
        for args in ({'date': a.start.date().isoformat()}, {'district': 'Mitte'}, {'activity': 'Bar'},
                     {'min_wage': '14.50'}, {'language': 'Englisch'}):
            html = self.html('/shifts', **args)
            self.assertIn('AAA', html, args)
            self.assertNotIn('BBB', html, args)
        self.assertIn('BBB', self.html('/shifts', min_wage='14.10'))
        self.assertIn('AAA', self.html('/shifts', language='Deutsch'))

    def test_invalid_filter_is_reported(self):
        self.shift()
        for args in ({'date': 'x'}, {'min_wage': 'nan'}, {'min_wage': '-1'}, {'district': 'x'}):
            self.assertIn('Filter ungültig', self.html('/shifts', **args), args)
            self.assertEqual(self.client.get('/api/shifts', query_string=args).status_code, 400, args)

    def test_book(self):
        s = self.shift()
        self.assertEqual(self.book(s), 1)
        self.assertEqual(self.book(s), 1)  # nicht doppelt

    def test_book_rejects_closed_shifts(self):
        full = self.shift()
        self.booking(full, self.other, 'confirmed')
        for s in (full, self.shift(in_hours=-1), self.shift(cancelled=True)):
            self.assertEqual(self.book(s), 0)

    def test_book_rejects_overlap_but_allows_adjacent(self):
        first = self.shift()
        self.booking(first)
        self.assertEqual(self.book(self.shift(in_hours=105)), 0)
        self.assertEqual(self.book(self.shift(start=first.end, end=first.end + timedelta(hours=2))), 1)

    def test_rejected_booking_blocks_only_that_shift(self):
        s = self.shift()
        self.booking(s, status='rejected')
        self.assertEqual(self.book(s), 1)
        self.assertEqual(self.book(self.shift()), 1)

    def test_book_needs_enrolment_on_shift_day(self):
        s = self.shift()
        for until, expected in ((None, 0), (s.start.date() - timedelta(days=1), 0), (s.start.date(), 1)):
            self.student.enrolled_until = until
            db.session.commit()
            self.assertEqual(self.book(s), expected, until)

    def test_cancel_until_24h_before(self):
        early, late = self.shift(in_hours=24.1), self.shift(in_hours=23.9)
        for s in (early, late):
            self.client.post(f'/bookings/{self.booking(s).id}/cancel')
        self.assertEqual(self.count(early), 0)
        self.assertEqual(self.count(late), 1)

    def test_cannot_cancel_rejected_or_foreign_booking(self):
        s = self.shift(positions=2)
        self.client.post(f"/bookings/{self.booking(s, status='rejected').id}/cancel")
        self.assertEqual(self.count(s), 1)
        foreign = self.booking(s, self.other)
        self.assertEqual(self.client.post(f'/bookings/{foreign.id}/cancel').status_code, 404)

    def test_my_shifts_by_status(self):
        self.booking(self.shift(title='REQ'))
        self.booking(self.shift(title='CONF', in_hours=200), status='confirmed')
        self.booking(self.shift(title='DONE', in_hours=-100), status='confirmed')
        for status, title in (('requested', 'REQ'), ('confirmed', 'CONF'), ('completed', 'DONE')):
            html = self.html('/my-shifts', status=status)
            for t in ('REQ', 'CONF', 'DONE'):
                self.assertEqual(t in html, t == title)

    def test_detail(self):
        s = self.shift(hours=6)
        self.assertIn('90,00 €', self.html(f'/shifts/{s.id}'))
        self.assertEqual(self.client.get('/shifts/999').status_code, 404)

    def test_earnings_and_tip(self):
        b = self.booking(self.shift(in_hours=-100), status='confirmed', hours_worked=Decimal('5.5'))
        self.booking(self.shift(in_hours=-200, title='UNBESTÄTIGT'), status='confirmed')
        self.client.post(f'/bookings/{b.id}/tip', data={'tip': '7.50'})
        html = self.html('/earnings')
        for text in ('82,50 €', '7,50 €', '90,00 €', '5.50'):
            self.assertIn(text, html)
        self.assertNotIn('UNBESTÄTIGT', html)
        self.client.post(f'/bookings/{b.id}/tip', data={'tip': '-1'})
        self.assertEqual(self.reload(b).tip, Decimal('7.50'))
        self.login(self.other)
        self.assertEqual(self.client.post(f'/bookings/{b.id}/tip', data={'tip': '1'}).status_code, 404)


class AccountTest(BaseTest):
    def setUp(self):
        super().setUp()
        self.client = app.test_client()

    def register(self, **kw):
        data = dict(role='student', name='Neu', email='Neu@Beispiel.de ', password='12345678') | kw
        return self.client.post('/register', data=data)

    def test_register_and_login(self):
        self.assertEqual(self.register().headers['Location'], '/profile')
        user = db.session.scalar(db.select(User).filter_by(email='neu@beispiel.de'))
        self.assertNotIn('12345678', user.password_hash)
        self.client = app.test_client()
        bad = self.client.post('/login', data={'email': 'neu@beispiel.de', 'password': 'falsch'})
        self.assertIn('falsch', bad.get_data(as_text=True))
        good = self.client.post('/login', data={'email': 'NEU@beispiel.de', 'password': '12345678'})
        self.assertEqual(good.headers['Location'], '/shifts')
        self.client.post('/logout')
        self.assertEqual(self.client.get('/my-shifts').headers['Location'], '/login')

    def test_register_validation(self):
        before = self.total(User)
        for kw in ({'password': '1234567'}, {'email': 'x'}, {'email': 'LENA@beispiel.de'}, {'role': 'admin'},
                   {'name': ' '}):
            self.assertEqual(self.register(**kw).status_code, 200, kw)
        self.assertEqual(self.total(User), before)

    def test_roles(self):
        s = self.shift()
        student = ['/my-shifts', '/earnings']
        company = ['/company/shifts', '/company/shifts/new', '/company/templates', '/company/templates/new',
                   f'/company/shifts/{s.id}/requests', f'/company/shifts/{s.id}/edit']
        for url in student + company + ['/profile']:
            self.assertEqual(self.client.get(url).headers.get('Location'), '/login', url)
        self.assertEqual(self.client.get('/api/bookings').status_code, 401)
        self.login(self.student)
        for url in company:
            self.assertEqual(self.client.get(url).status_code, 403, url)
        self.login(self.company)
        for url in student + ['/api/bookings']:
            self.assertEqual(self.client.get(url).status_code, 403, url)
        self.assertEqual(self.client.post(f'/shifts/{s.id}/book').status_code, 403)
        for url in company:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_profiles(self):
        self.student.languages = {'Polnisch': 'Gut', 'Deutsch': 'Gut'}
        db.session.commit()
        self.login(self.student)
        self.client.post('/profile', data={
            'name': 'Lena M.', 'enrolled_until': '2030-03-31', 'german': '', 'english': 'Fließend'})
        student = self.reload(self.student)
        self.assertEqual((student.name, student.enrolled_until), ('Lena M.', date(2030, 3, 31)))
        self.assertEqual(student.languages, {'Deutsch': '', 'Englisch': 'Fließend', 'Polnisch': 'Gut'})

        self.login(self.company)
        self.client.post('/profile', data={'name': 'Café', 'district': '', 'industry': '', 'default_district': 'Mitte',
                                           'default_wage': '10'})
        self.assertIsNone(self.reload(self.company).default_wage)  # unter Mindestlohn
        self.client.post('/profile', data={'name': 'Café', 'district': '', 'industry': '', 'default_district': 'Wedding',
                                           'default_wage': '17.25'})
        html = self.html('/company/shifts/new')
        self.assertIn('17.25', html)
        self.assertIn('<option selected value="Wedding">', html)

    def test_language_is_saved(self):
        self.client.post('/lang/en')
        self.assertIn('Open shifts', self.html('/shifts'))
        self.login(self.student)
        self.assertIn('Offene Schichten', self.html('/shifts'))
        self.client.post('/lang/en')
        self.login(self.student)  # neue Sitzung
        html = self.html('/shifts')
        self.assertIn('Open shifts', html)
        self.assertIn('All districts', html)
        self.assertEqual(self.client.post('/lang/fr').status_code, 404)
        self.client.post('/lang/de')
        self.assertIn('Offene Schichten', self.html('/shifts'))

    def test_form_errors_are_translated(self):
        self.login(self.company)
        data = dict(title='x', activity='Bar', date='2030-01-01', start_time='10:00', end_time='12:00',
                    district='Mitte', hourly_wage='5', positions='1', language='Deutsch')
        for lang, text in (('en', 'below the minimum wage'), ('de', 'unter dem Mindestlohn')):
            self.client.post(f'/lang/{lang}')
            self.assertIn(text, self.client.post('/company/shifts/new', data=data).get_data(as_text=True))

    def test_all_texts_are_translated(self):
        texts = set(forms.ACTIVITIES + forms.INDUSTRIES + forms.LANGUAGES + forms.LEVELS + WEEKDAYS)
        texts |= set(STATUS_TEXT.values())
        for path in glob.glob('templates/*.html') + ['app.py', 'db.py', 'forms.py']:
            with open(path, encoding='utf-8') as f:
                source = f.read()
            texts |= set(re.findall(r"\b_\('([^']+)'\)", source))
            texts |= set(re.findall(r"(?:message=|ValidationError\()'([^']+)'", source))
        with app.test_request_context():
            app.preprocess_request()
            for cls in (forms.LoginForm, forms.RegisterForm, forms.StudentProfileForm, forms.CompanyProfileForm,
                        forms.ShiftForm, forms.HoursForm, forms.RatingForm, forms.TipForm, forms.ShiftFilterForm):
                for field in cls():
                    texts.add(field.label.text)
                    texts |= {label for value, label in getattr(field, 'choices', [])}
        texts -= set(forms.DISTRICTS) | {'CSRF Token'} | {'★' * n for n in range(1, 6)}
        self.assertEqual(sorted(texts - set(EN)), [])

    def test_csrf_in_forms(self):
        self.login(self.company)
        app.config['WTF_CSRF_ENABLED'] = True
        self.addCleanup(app.config.update, WTF_CSRF_ENABLED=False)
        self.client.post('/profile', data={'name': 'Nein', 'district': '', 'industry': '', 'default_district': ''})
        self.assertEqual(self.reload(self.company).name, 'cafe')
        self.assertIn('csrf_token', self.html('/profile'))


class CompanyTest(BaseTest):
    def setUp(self):
        super().setUp()
        self.login(self.company)

    def data(self, **kw):
        return dict(title='Neu', activity='Service', date=(date.today() + timedelta(days=5)).isoformat(),
                    start_time='18:00', end_time='01:00', district='Mitte', hourly_wage='15', positions='2',
                    language='Deutsch', description='') | kw

    def test_create_shift_over_midnight(self):
        self.client.post('/company/shifts/new', data=self.data())
        s = db.session.scalar(db.select(Shift))
        self.assertEqual((s.company_id, s.hours(), s.positions), (self.company.id, 7, 2))

    def test_create_shift_validation(self):
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        for kw in ({'hourly_wage': '11'}, {'hourly_wage': 'nan'}, {'date': yesterday}, {'date': ''},
                   {'end_time': '18:00'}, {'positions': '0'}, {'title': ' '}, {'activity': ''}, {'district': 'x'}):
            self.assertEqual(self.client.post('/company/shifts/new', data=self.data(**kw)).status_code, 200, kw)
        self.assertEqual(self.total(Shift), 0)

    def test_min_wage_depends_on_date(self):
        self.assertEqual(forms.min_wage(date(2026, 12, 31)), Decimal('13.90'))
        self.assertEqual(forms.min_wage(date(2027, 1, 1)), Decimal('14.60'))

    def test_edit_shift(self):
        s = self.shift(positions=3)
        self.client.post(f'/company/shifts/{s.id}/edit', data=self.data(title='Geändert'))
        self.assertEqual(self.reload(s).title, 'Geändert')
        self.booking(s, status='confirmed')
        self.booking(s, self.other, status='confirmed')
        for kw in ({'hourly_wage': '16'}, {'start_time': '17:00'}, {'district': 'Wedding'}, {'positions': '1'}):
            self.client.post(f'/company/shifts/{s.id}/edit', data=self.data(**(dict(title='Nein') | kw)))
            self.assertEqual(self.reload(s).title, 'Geändert', kw)
        self.client.post(f'/company/shifts/{s.id}/edit', data=self.data(title='Nur Titel'))
        self.assertEqual(self.reload(s).title, 'Nur Titel')

    def test_past_shift_cannot_be_changed(self):
        s = self.shift(in_hours=-1)
        self.assertEqual(self.client.get(f'/company/shifts/{s.id}/edit').status_code, 404)
        self.client.post(f'/company/shifts/{s.id}/cancel')
        self.assertFalse(self.reload(s).cancelled)

    def test_cancel_shift(self):
        s = self.shift()
        b = self.booking(s, status='confirmed')
        self.client.post(f'/company/shifts/{s.id}/cancel')
        self.assertTrue(self.reload(s).cancelled)
        self.assertEqual(self.reload(b).get_status(), 'cancelled')

    def test_foreign_objects_are_hidden(self):
        s = self.shift(in_hours=-100)
        b = self.booking(self.shift())
        t = self.template()
        self.login(self.rival)
        for url in (f'/company/shifts/{s.id}/requests', f'/company/shifts/{s.id}/edit',
                    f'/company/templates/{t.id}/edit',
                    f'/company/shifts/new?template={t.id}', f'/company/shifts/new?repost={s.id}'):
            self.assertEqual(self.client.get(url).status_code, 404, url)
        for url in (f'/company/shifts/{s.id}/cancel', f'/company/bookings/{b.id}/confirm',
                    f'/company/bookings/{b.id}/reject', f'/company/templates/{t.id}/delete'):
            self.assertEqual(self.client.post(url).status_code, 404, url)

    def template(self):
        self.client.post('/company/templates/new', data=self.data(title='Vorlage'))
        return db.session.scalar(db.select(ShiftTemplate))

    def test_templates(self):
        t = self.template()
        self.assertEqual((t.title, self.total(Shift)), ('Vorlage', 0))
        html = self.html('/company/shifts/new', template=t.id)
        self.assertIn('value="Vorlage"', html)
        self.assertIn('value="18:00"', html)
        self.client.post(f'/company/shifts/new?template={t.id}', data=self.data(title='Vorlage'))
        self.assertEqual(self.total(Shift), 1)
        self.client.post(f'/company/templates/{t.id}/edit', data=self.data(title='Anders'))
        self.assertIn('Anders', self.html('/company/templates'))
        self.client.post('/company/shifts/new', data=self.data(title='Zweite', save_template='y'))
        self.client.post('/company/templates/new', data=self.data(title=''))  # ungültig
        self.assertEqual(self.total(ShiftTemplate), 2)
        self.client.post(f'/company/templates/{t.id}/delete')
        self.assertEqual(self.total(ShiftTemplate), 1)

    def test_repost_keeps_everything_but_date(self):
        s = self.shift(in_hours=-100, title='Alt')
        html = self.html('/company/shifts/new', repost=s.id)
        self.assertIn('value="Alt"', html)
        self.assertNotIn(s.start.date().isoformat(), html)

    def test_overview_groups(self):
        self.shift(title='AAA')
        self.booking(self.shift(title='BBB'), status='confirmed')
        self.shift(title='CCC', in_hours=-100)
        for status, title in (('open', 'AAA'), ('filled', 'BBB'), ('past', 'CCC')):
            html = self.html('/company/shifts', status=status)
            for t in ('AAA', 'BBB', 'CCC'):
                self.assertEqual(t in html, t == title)

    def decide(self, booking, action='confirm'):
        self.client.post(f'/company/bookings/{booking.id}/{action}')
        return self.reload(booking).status

    def test_confirm_and_reject(self):
        s = self.shift()
        a, b = self.booking(s), self.booking(s, self.other)
        self.assertIn('lena', self.html(f'/company/shifts/{s.id}/requests'))
        self.assertNotIn('lena@beispiel.de', self.html(f'/company/shifts/{s.id}/requests'))
        self.assertEqual(self.decide(a), 'confirmed')
        self.assertIn('lena@beispiel.de', self.html(f'/company/shifts/{s.id}/requests'))
        self.assertEqual(self.decide(b), 'requested')  # schon voll
        self.assertEqual(self.decide(b, 'reject'), 'rejected')
        self.assertEqual(self.decide(a, 'reject'), 'confirmed')  # schon entschieden

    def test_confirm_checks_time(self):
        self.booking(self.shift(), status='confirmed')
        self.assertEqual(self.decide(self.booking(self.shift())), 'requested')
        self.assertEqual(self.decide(self.booking(self.shift(in_hours=-1))), 'requested')

    def test_complete_shift(self):
        s = self.shift(in_hours=-100, positions=2)
        a, b = self.booking(s, status='confirmed'), self.booking(s, self.other, status='confirmed')
        self.assertIn('Stunden bestätigen', self.html(f'/company/shifts/{s.id}/requests'))
        for booking, hours in ((a, '6'), (b, '25'), (b, 'nan'), (b, '')):
            self.client.post(f'/company/bookings/{booking.id}/hours', data={'hours_worked': hours})
        self.assertEqual((self.reload(a).hours_worked, self.reload(b).hours_worked), (6, None))
        self.client.post(f'/company/bookings/{b.id}/hours', data={'hours_worked': '0'})
        self.assertEqual(self.reload(b).hours_worked, 0)
        for other in (self.shift(), self.shift(in_hours=-9, cancelled=True)):
            booking = self.booking(other, status='confirmed')
            self.assertEqual(self.client.get(f'/company/bookings/{booking.id}/hours').status_code, 404)

    def test_ratings_both_ways(self):
        b = self.booking(self.shift(in_hours=-100), status='confirmed')
        by_company, by_student = f'/company/bookings/{b.id}/rate', f'/bookings/{b.id}/rate'
        self.client.post(by_company, data={'rating': '6'})
        self.assertIsNone(self.reload(b).rating_of_student)
        self.client.post(by_company, data={'rating': '4', 'comment': 'Pünktlich'})
        self.assertEqual(self.client.post(by_company, data={'rating': '1'}).status_code, 404)  # nur einmal
        self.login(self.student)
        self.assertIn('Pünktlich', self.html('/profile'))
        self.client.post(by_student, data={'rating': '5'})
        b = self.reload(b)
        self.assertEqual((b.rating_of_student, b.rating_of_company), (4, 5))
        future = self.booking(self.shift(), status='confirmed')
        self.assertEqual(self.client.get(f'/bookings/{future.id}/rate').status_code, 404)
        self.login(self.other)
        self.assertEqual(self.client.get(by_student).status_code, 404)
        self.login(self.rival)
        self.assertEqual(self.client.get(by_company).status_code, 404)
        self.assertEqual(self.client.post(f'/company/bookings/{b.id}/hours', data={'hours_worked': '1'}).status_code, 404)

    def test_api(self):
        s = self.shift()
        self.booking(s)
        self.assertEqual([x['id'] for x in self.client.get('/api/shifts').json], [s.id])
        self.assertEqual(self.client.get('/api/shifts?district=Wedding').json, [])
        self.login(self.student)
        result = self.client.get('/api/bookings').json
        self.assertEqual((len(result), result[0]['status'], result[0]['shift']['id']), (1, 'requested', s.id))


if __name__ == '__main__':
    unittest.main()
