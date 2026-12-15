"""OneShift: alternative design experiments. Run from repository root on test branch only."""
import argparse
import ast
import os
import subprocess
from pathlib import Path


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f'Expected exactly one occurrence: {old!r}. No changes written.')
    return text.replace(old, new, 1)


def function_edit(source, name, transform):
    node = next((n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == name), None)
    if node is None:
        raise SystemExit(f'Function {name} not found.')
    lines = source.splitlines(keepends=True)
    start = min([node.lineno] + [n.lineno for n in node.decorator_list]) - 1
    end = node.end_lineno
    return ''.join(lines[:start]) + transform(''.join(lines[start:end])) + ''.join(lines[end:])


def class_column(source, name, anchor, column):
    node = next(n for n in ast.parse(source).body if isinstance(n, ast.ClassDef) and n.name == name)
    lines = source.splitlines(keepends=True)
    section = ''.join(lines[node.lineno-1:node.end_lineno])
    section = replace_once(section, anchor, anchor + '\n' + column)
    return ''.join(lines[:node.lineno-1]) + section + ''.join(lines[node.end_lineno:])


def apply(which):
    branch = subprocess.check_output(['git', 'branch', '--show-current'], text=True).strip()
    expected = {'07': 'dd.07-status-speichern', '08': 'dd.08-api-token'}[which]
    if branch != expected:
        raise SystemExit(f'Wrong branch: {branch}. Expected: {expected}')
    if subprocess.check_output(['git','status','--porcelain','--','app.py','db.py'], text=True).strip():
        raise SystemExit('app.py or db.py already changed; inspect first.')
    db_path, app_path = Path('db.py'), Path('app.py')
    d, a = db_path.read_text(encoding='utf-8'), app_path.read_text(encoding='utf-8')
    if which == '07':
        d = class_column(d, 'Shift', "    cancelled = db.Column(db.Boolean, nullable=False, default=False)", "    saved_status = db.Column(db.String(20), nullable=False, default='open')")
        a = function_edit(a, 'confirm_booking', lambda s: replace_once(s, "        booking.status = 'confirmed'\n", "        booking.status = 'confirmed'\n        if booking.shift.free_spots() <= 0:\n            booking.shift.saved_status = 'filled'\n"))
        # Only a confirmed cancellation frees a place; cancelling a request must not open a full shift.
        a = function_edit(a, 'cancel_booking', lambda s: replace_once(s, '        db.session.delete(booking)\n', "        if booking.status == 'confirmed':\n            booking.shift.saved_status = 'open'\n        db.session.delete(booking)\n"))
    else:
        d = class_column(d, 'User', "    lang = db.Column(db.String(2), nullable=False, default='de')", '    api_token = db.Column(db.String(64), unique=True)')
        def token_api(s):
            s = replace_once(s, '@student_required\n', '')
            s = replace_once(s, '    result = []\n', "    header = request.headers.get('Authorization', '')\n    if not header.startswith('Bearer '):\n        abort(401)\n    token = header[len('Bearer '):].strip()\n    if not token:\n        abort(401)\n    user = db.session.execute(db.select(User).filter_by(api_token=token)).scalar_one_or_none()\n    if user is None:\n        abort(401)\n    if user.role != 'student':\n        abort(403)\n    result = []\n")
            return replace_once(s, 'g.user.bookings', 'user.bookings')
        a = function_edit(a, 'api_bookings', token_api)
    ast.parse(a); ast.parse(d)
    db_path.write_text(d, encoding='utf-8'); app_path.write_text(a, encoding='utf-8')
    print('Experiment changes written. Inspect git diff before commit.')


def test(which):
    # Must be set before imports. No persistent database or real account is touched.
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    from app import app
    from db import db, User, Shift, Booking
    from datetime import datetime, timedelta, date
    import secrets
    from werkzeug.security import generate_password_hash
    assert app.config['SQLALCHEMY_DATABASE_URI'] == 'sqlite:///:memory:'
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    with app.app_context():
        db.create_all()
        def user(name, role):
            u = User(name=name, role=role, email=name+'@example.invalid', password_hash=generate_password_hash('local-only-example'), enrolled_until=date.today()+timedelta(days=365))
            db.session.add(u); db.session.flush(); return u
        company, student, other = user('company','company'), user('student','student'), user('other','student')
        def shift(title, offset=100):
            start = datetime.now()+timedelta(hours=offset)
            s = Shift(company_id=company.id, title=title, activity='Service', district='Mitte', language='Deutsch', hourly_wage=15, positions=1, start=start, end=start+timedelta(hours=4))
            db.session.add(s); db.session.flush(); return s
        future = shift('Future')
        b = Booking(shift_id=future.id, student_id=student.id, status='requested')
        db.session.add(b); db.session.commit()
        def client_for(u):
            c=app.test_client()
            with c.session_transaction() as session: session['user_id']=u.id
            return c
        if which == '07':
            past = shift('Past', -48); db.session.commit()
            sid, bid, pid = future.id, b.id, past.id
            def state(id):
                db.session.expire_all(); s=db.session.get(Shift,id); return s.saved_status, s.get_status()
            assert state(sid)==('open','open')
            assert client_for(company).post(f'/company/bookings/{bid}/confirm').status_code==302
            assert state(sid)==('filled','filled'); print('confirmation: filled / filled')
            assert client_for(student).post(f'/bookings/{bid}/cancel').status_code==302
            assert state(sid)==('open','open'); print('cancellation: open / open')
            assert state(pid)==('open','past'); print('past shift: open / past')
            s=db.session.get(Shift,sid); s.cancelled=True; db.session.commit()
            assert state(sid)==('open','past'); print('cancelled shift: open / past')
        else:
            token, other_token, company_token = [secrets.token_urlsafe(32) for _ in range(3)]
            student.api_token=token; other.api_token=other_token; company.api_token=company_token; db.session.commit()
            c=app.test_client()
            def call(t=None):
                return c.get('/api/bookings', headers={} if t is None else {'Authorization':'Bearer '+t})
            assert call().status_code==401; print('no token: 401')
            assert call('invalid').status_code==401; print('invalid token: 401')
            r=call(token); assert r.status_code==200 and [x['id'] for x in r.json]==[b.id]; print('student token: 200, own booking only')
            assert call(other_token).json==[]; print('other student token: 200, empty list')
            assert call(company_token).status_code==403; print('company token: 403')
            assert client_for(student).get('/api/bookings').status_code==401; print('session only: 401')
            assert c.get('/api/shifts').status_code==200; print('public shifts: 200')
    print('All experiment assertions passed.')

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('mode', choices=['apply','test']); p.add_argument('decision', choices=['07','08']); args=p.parse_args()
    if args.mode=='apply': apply(args.decision)
    else:
        import sys
        sys.path.insert(0,str(Path.cwd()))
        test(args.decision)
