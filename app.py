from datetime import datetime, timedelta
from functools import wraps

from flask import Flask, abort, flash, g, redirect, render_template, request, session, url_for
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY='nur-fuer-die-entwicklung',
    SESSION_COOKIE_SAMESITE='Lax'
)

bootstrap = Bootstrap5(app)


import forms
from db import User, db, Shift, ShiftTemplate, Booking, euro
from translations import _

# in allen Templates verfügbar
app.jinja_env.globals['_'] = _


# Login und Rollen

@app.before_request
def load_user():
    g.user = None
    if 'user_id' in session:
        g.user = db.session.get(User, session['user_id'])
    if g.user:
        g.lang = g.user.lang
    else:
        g.lang = session.get('lang', 'de')


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if g.user is None:
            abort(401)
        return func(*args, **kwargs)
    return wrapper


def student_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if g.user is None:
            abort(401)
        if g.user.role != 'student':
            abort(403)
        return func(*args, **kwargs)
    return wrapper


def company_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if g.user is None:
            abort(401)
        if g.user.role != 'company':
            abort(403)
        return func(*args, **kwargs)
    return wrapper


@app.errorhandler(401)
def not_logged_in(e):
    if request.path.startswith('/api/'):
        return {'error': 'Nicht angemeldet'}, 401
    flash(_('Bitte melde dich an.'), 'warning')
    return redirect(url_for('login'))


@app.route('/')
def index():
    return render_template('index.html')


def find_user(email):
    query = db.select(User).filter_by(email=email.strip().lower())
    return db.session.execute(query).scalar()


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = forms.LoginForm()
    if form.validate_on_submit():
        user = find_user(form.email.data)
        if user and user.check_password(form.password.data):
            session.clear()
            session['user_id'] = user.id
            if user.role == 'student':
                return redirect(url_for('shifts'))
            return redirect(url_for('company_shifts'))
        flash(_('E-Mail oder Passwort ist falsch.'), 'danger')
    return render_template('login.html', form=form)


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = forms.RegisterForm()
    if form.validate_on_submit():
        if find_user(form.email.data):
            flash(_('Diese E-Mail ist bereits registriert.'), 'danger')
        else:
            user = User(
                role=form.role.data,
                name=form.name.data.strip(),
                email=form.email.data.strip().lower(),
                lang=g.lang
            )
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            session.clear()
            session['user_id'] = user.id
            flash(_('Willkommen! Bitte vervollständige dein Profil.'), 'success')
            return redirect(url_for('profile'))
    return render_template('register.html', form=form)


@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    session['lang'] = g.lang
    return redirect(url_for('index'))


@app.route('/lang/<lang>', methods=['POST'])
def set_lang(lang):
    if lang not in ['de', 'en']:
        abort(404)
    session['lang'] = lang
    if g.user:
        g.user.lang = lang
        db.session.commit()
    return redirect(request.referrer or url_for('index'))


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if g.user.role == 'company':
        return company_profile()
    form = forms.StudentProfileForm(obj=g.user)
    if request.method == 'GET':
        form.german.data = g.user.languages.get('Deutsch', '')
        form.english.data = g.user.languages.get('Englisch', '')
    elif form.validate():
        languages = dict(g.user.languages)
        languages['Deutsch'] = form.german.data
        languages['Englisch'] = form.english.data
        g.user.languages = languages
        g.user.name = form.name.data.strip()
        g.user.phone = form.phone.data
        g.user.enrolled_until = form.enrolled_until.data
        g.user.about = form.about.data
        db.session.commit()
        flash(_('Profil gespeichert.'), 'success')
        return redirect(url_for('profile'))
    return render_template('profile.html', form=form)


def company_profile():
    form = forms.CompanyProfileForm(obj=g.user)
    if form.validate_on_submit():
        form.populate_obj(g.user)
        db.session.commit()
        flash(_('Profil gespeichert.'), 'success')
        return redirect(url_for('profile'))
    return render_template('profile.html', form=form)

def get_shift(id):  
    shift = db.session.get(Shift, id) 
    if shift is None: 
        abort(404)  
    return shift 

def get_own_shift(id):   
    shift = get_shift(id) 
    if shift.company_id != g.user.id:  
        abort(404)  
    return shift

def get_own_template(id):  
    template = db.session.get(ShiftTemplate, id)  
    if template is None or template.company_id != g.user.id:  
        abort(404)  
    return template 

def has_overlap(student, shift, statuses):
    for booking in student.bookings:
        other = booking.shift
        if other.id == shift.id or other.cancelled:
            continue
        if booking.status not in statuses:
            continue
        if other.start < shift.end and other.end > shift.start:
            return True
    return False


def booking_error(shift):
    if shift.cancelled:
        return _('Diese Schicht wurde abgesagt.')
    if shift.start <= datetime.now():
        return _('Diese Schicht hat bereits begonnen.')
    for booking in g.user.bookings:
        if booking.shift_id == shift.id:
            return _('Du hast diese Schicht bereits angefragt.')
    if shift.free_spots() <= 0:
        return _('Diese Schicht ist bereits besetzt.')
    if g.user.enrolled_until is None or g.user.enrolled_until < shift.start.date():
        return _('Du musst am Tag der Schicht immatrikuliert sein. Bitte aktualisiere dein Profil.')
    if has_overlap(g.user, shift, ['requested', 'confirmed']):
        return _('Du hast zu dieser Zeit bereits eine andere Schicht.')
    return None


def matches_filter(shift, form):
    if form.date.data and shift.start.date() != form.date.data:
        return False
    if form.district.data and shift.district != form.district.data:
        return False
    if form.activity.data and shift.activity != form.activity.data:
        return False
    if form.min_wage.data and shift.hourly_wage < form.min_wage.data:
        return False
    # passt auch bei "Deutsch oder Englisch"
    if form.language.data and form.language.data not in shift.language:
        return False
    return True


def open_shifts(form):
    valid = form.validate()
    found_shifts = []
    for shift in db.session.execute(db.select(Shift).order_by(Shift.start)).scalars():
        if shift.get_status() != 'open':
            continue
        if valid and not matches_filter(shift, form):
            continue
        found_shifts.append(shift)
    return found_shifts


@app.route('/shifts')
def shifts():
    form = forms.ShiftFilterForm(request.args)
    return render_template('shifts.html', shifts=open_shifts(form), form=form)


@app.route('/shifts/<int:id>')
def shift_detail(id):
    shift = get_shift(id)
    error = None
    if g.user and g.user.role == 'student':
        error = booking_error(shift)
    return render_template('shift_detail.html', shift=shift, error=error)


@app.route('/shifts/<int:id>/book', methods=['POST'])
@student_required
def book_shift(id):
    shift = get_shift(id)
    error = booking_error(shift)
    if error:
        flash(error, 'danger')
        return redirect(url_for('shift_detail', id=id))
    db.session.add(Booking(shift_id=shift.id, student_id=g.user.id))
    db.session.commit()
    flash(_('Schicht angefragt. Das Unternehmen bestätigt deine Anfrage.'), 'success')
    return redirect(url_for('my_shifts'))


def get_own_booking(id):
    booking = db.session.get(Booking, id)
    if booking is None or booking.student_id != g.user.id:
        abort(404)
    return booking


@app.route('/my-shifts')
@student_required
def my_shifts():
    status = request.args.get('status', '')
    bookings = []
    for booking in g.user.bookings:
        if status == '' or booking.get_status() == status:
            bookings.append(booking)
    return render_template('my_shifts.html', bookings=bookings)


@app.route('/bookings/<int:id>/cancel', methods=['POST'])
@student_required
def cancel_booking(id):
    booking = get_own_booking(id)
    if booking.can_cancel():
        db.session.delete(booking)
        db.session.commit()
        flash(_('Schicht storniert.'), 'success')
    else:
        flash(_('Stornieren ist nur bis 24 Stunden vor Beginn möglich.'), 'danger')
    return redirect(url_for('my_shifts'))


@app.route('/earnings')
@student_required
def earnings():
    bookings = []
    hours = 0
    wage = 0
    tip = 0
    for booking in g.user.bookings:
        if booking.hours_worked is not None:
            bookings.append(booking)
            hours += booking.hours_worked
            wage += booking.wage()
            tip += booking.tip or 0
    return render_template(
        'earnings.html', bookings=bookings, hours=hours, wage=euro(wage), tip=euro(tip),
        total=euro(wage + tip)
    )


@app.route('/bookings/<int:id>/tip', methods=['GET', 'POST'])
@student_required
def save_tip(id):
    booking = get_own_booking(id)
    if booking.hours_worked is None:
        abort(404)
    form = forms.TipForm(obj=booking)
    if form.validate_on_submit():
        booking.tip = form.tip.data
        db.session.commit()
        flash(_('Trinkgeld gespeichert.'), 'success')
        return redirect(url_for('earnings'))
    return render_template('form.html', form=form, heading=_('Trinkgeld eintragen'))


def fill_shift(shift, form):
    shift.title = form.title.data.strip()
    shift.activity = form.activity.data
    shift.district = form.district.data
    shift.language = form.language.data
    shift.description = form.description.data
    shift.hourly_wage = form.hourly_wage.data
    shift.positions = form.positions.data
    shift.start = datetime.combine(form.date.data, form.start_time.data)
    shift.end = datetime.combine(form.date.data, form.end_time.data)
    # Schicht ist Nachtschicht, Endzeit ist nächster Tag
    if shift.end <= shift.start:
        shift.end = shift.end + timedelta(days=1)

@app.route('/company/shifts')
@company_required
def company_shifts():
    status = request.args.get('status', '')
    found_shifts = []
    for shift in g.user.shifts:
        if status == '' or shift.get_status() == status:
            found_shifts.append(shift)
    return render_template('company_shifts.html', shifts=found_shifts)

@app.route('/company/shifts/new', methods=['GET', 'POST'])
@company_required
def create_shift():
    template_id = request.args.get('template', type=int)
    repost_id = request.args.get('repost', type=int)

    # Formular vorausfüllen
    if template_id:
        form = forms.ShiftForm(obj=get_own_template(template_id))
    elif repost_id:
        shift = get_own_shift(repost_id)
        form = forms.ShiftForm(
            obj=shift, start_time=shift.start.time(), end_time=shift.end.time())
    else:
        form = forms.ShiftForm(
            district=g.user.default_district, hourly_wage=g.user.default_wage)

    if form.validate_on_submit():
        shift = Shift(company_id=g.user.id)
        fill_shift(shift, form)
        db.session.add(shift)
        if form.save_template.data:
            template = ShiftTemplate(company_id=g.user.id)
            form.populate_obj(template)
            db.session.add(template)
        db.session.commit()
        flash(_('Schicht veröffentlicht.'), 'success')
        return redirect(url_for('company_shifts'))
    return render_template('form.html', form=form, heading=_('Neue Schicht'))

# Edit Shift
@app.route('/company/shifts/<int:id>/edit', methods=['GET', 'POST'])
@company_required
def edit_shift(id):
    shift = get_own_shift(id)
    if shift.get_status() == 'past':
        abort(404)
    form = forms.ShiftForm(
        obj=shift, date=shift.start.date(), start_time=shift.start.time(),
        end_time=shift.end.time())
    del form.save_template
    if form.validate_on_submit():
        confirmed = shift.count_bookings('confirmed')
        changed = (
            form.date.data != shift.start.date()
            or form.start_time.data != shift.start.time()
            or form.end_time.data != shift.end.time()
            or form.district.data != shift.district
            or form.hourly_wage.data != shift.hourly_wage
        )
        if confirmed > 0 and changed:
            flash(_('Zeit, Ort und Lohn sind fest, weil bereits jemand bestätigt ist.'), 'danger')
        elif form.positions.data < confirmed:
            flash(_('Es sind bereits mehr Personen bestätigt.'), 'danger')
        else:
            fill_shift(shift, form)
            db.session.commit()
            flash(_('Schicht gespeichert.'), 'success')
            return redirect(url_for('company_shifts'))
    return render_template('form.html', form=form, heading=_('Schicht bearbeiten'))

@app.route('/company/shifts/<int:id>/cancel', methods=['POST'])
@company_required
def cancel_shift(id):
    shift = get_own_shift(id)
    if shift.get_status() == 'past':
        flash(_('Diese Schicht kann nicht mehr abgesagt werden.'), 'danger')
    else:
        shift.cancelled = True
        db.session.commit()
        flash(_('Schicht abgesagt.'), 'success')
    return redirect(url_for('company_shifts'))


@app.route('/company/templates')
@company_required
def shift_templates():
    return render_template('shift_templates.html', templates=g.user.templates)


@app.route('/company/templates/new', methods=['GET', 'POST'])
@company_required
def create_template():
    form = forms.ShiftTemplateForm(
        district=g.user.default_district, hourly_wage=g.user.default_wage)
    if form.validate_on_submit():
        template = ShiftTemplate(company_id=g.user.id)
        form.populate_obj(template)
        db.session.add(template)
        db.session.commit()
        flash(_('Vorlage gespeichert.'), 'success')
        return redirect(url_for('shift_templates'))
    return render_template('form.html', form=form, heading=_('Neue Vorlage'))

@app.route('/company/templates/<int:id>/edit', methods=['GET', 'POST'])
@company_required
def edit_template(id):
    template = get_own_template(id)
    form = forms.ShiftTemplateForm(obj=template)
    if form.validate_on_submit():
        form.populate_obj(template)
        db.session.commit()
        flash(_('Vorlage gespeichert.'), 'success')
        return redirect(url_for('shift_templates'))
    return render_template('form.html', form=form, heading=_('Vorlage bearbeiten'))


@app.route('/company/templates/<int:id>/delete', methods=['POST'])
@company_required
def delete_template(id):
    db.session.delete(get_own_template(id))
    db.session.commit()
    flash(_('Vorlage gelöscht.'), 'success')
    return redirect(url_for('shift_templates'))


# Anfragen, Stunden, Bewertungen

def get_company_booking(id):
    booking = db.session.get(Booking, id)
    if booking is None or booking.shift.company_id != g.user.id:
        abort(404)
    return booking


@app.route('/company/shifts/<int:id>/requests')
@company_required
def shift_requests(id):
    return render_template('shift_requests.html', shift=get_own_shift(id))


@app.route('/company/bookings/<int:id>/confirm', methods=['POST'])
@company_required
def confirm_booking(id):
    booking = get_company_booking(id)
    if booking.get_status() != 'requested':
        flash(_('Diese Anfrage kann nicht mehr bearbeitet werden.'), 'danger')
    elif booking.shift.free_spots() <= 0:
        flash(_('Diese Schicht ist bereits besetzt.'), 'danger')
    elif has_overlap(booking.student, booking.shift, ['confirmed']):
        flash(_('Diese Person hat zu dieser Zeit bereits eine andere Schicht.'), 'danger')
    else:
        booking.status = 'confirmed'
        db.session.commit()
        flash(_('Anfrage bestätigt.'), 'success')
    return redirect(url_for('shift_requests', id=booking.shift_id))


@app.route('/company/bookings/<int:id>/reject', methods=['POST'])
@company_required
def reject_booking(id):
    booking = get_company_booking(id)
    if booking.get_status() != 'requested':
        flash(_('Diese Anfrage kann nicht mehr bearbeitet werden.'), 'danger')
    else:
        booking.status = 'rejected'
        db.session.commit()
        flash(_('Anfrage abgelehnt.'), 'success')
    return redirect(url_for('shift_requests', id=booking.shift_id))


@app.route('/company/bookings/<int:id>/hours', methods=['GET', 'POST'])
@company_required
def save_hours(id):
    booking = get_company_booking(id)
    if booking.get_status() != 'completed':
        abort(404)
    form = forms.HoursForm(hours_worked=booking.shift.hours())
    if form.validate_on_submit():
        booking.hours_worked = form.hours_worked.data
        db.session.commit()
        flash(_('Stunden bestätigt.'), 'success')
        return redirect(url_for('shift_requests', id=booking.shift_id))
    return render_template('form.html', form=form, heading=_('Stunden bestätigen'))


@app.route('/bookings/<int:id>/rate', methods=['GET', 'POST'])
@student_required
def rate_company(id):
    booking = get_own_booking(id)
    if booking.get_status() != 'completed' or booking.rating_of_company:
        abort(404)
    form = forms.RatingForm()
    if form.validate_on_submit():
        booking.rating_of_company = int(form.rating.data)
        booking.comment_of_company = form.comment.data
        db.session.commit()
        flash(_('Bewertung gespeichert.'), 'success')
        return redirect(url_for('my_shifts'))
    return render_template(
        'form.html', form=form, heading=_('Bewerten') + ': ' + booking.shift.company.name)


@app.route('/company/bookings/<int:id>/rate', methods=['GET', 'POST'])
@company_required
def rate_student(id):
    booking = get_company_booking(id)
    if booking.get_status() != 'completed' or booking.rating_of_student:
        abort(404)
    form = forms.RatingForm()
    if form.validate_on_submit():
        booking.rating_of_student = int(form.rating.data)
        booking.comment_of_student = form.comment.data
        db.session.commit()
        flash(_('Bewertung gespeichert.'), 'success')
        return redirect(url_for('shift_requests', id=booking.shift_id))
    return render_template('form.html', form=form, heading=_('Bewerten') + ': ' + booking.student.name)

# REST-API

def shift_to_dict(shift):
    return {
        'id': shift.id,
        'title': shift.title,
        'company': shift.company.name,
        'activity': shift.activity,
        'district': shift.district,
        'language': shift.language,
        'description': shift.description,
        'start': shift.start.isoformat(),
        'end': shift.end.isoformat(),
        'hourly_wage': float(shift.hourly_wage),
        'positions': shift.positions,
        'free_spots': shift.free_spots(),
    }


@app.route('/api/shifts')
def api_shifts():
    form = forms.ShiftFilterForm(request.args)
    found_shifts = open_shifts(form)
    if form.errors:
        return {'errors': form.errors}, 400
    return [shift_to_dict(shift) for shift in found_shifts]


@app.route('/api/bookings')
def api_bookings():
    header = request.headers.get('Authorization', '')
    if not header.startswith('Bearer '):
        abort(401)
    token = header[len('Bearer '):].strip()
    if not token:
        abort(401)
    user = db.session.execute(db.select(User).filter_by(api_token=token)).scalar_one_or_none()
    if user is None:
        abort(401)
    if user.role != 'student':
        abort(403)
    result = []
    for booking in user.bookings:
        result.append({
            'id': booking.id,
            'status': booking.get_status(),
            'shift': shift_to_dict(booking.shift),
        })
    return result
