from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user, login_required
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from sqlalchemy.exc import IntegrityError

auth = Blueprint('auth', __name__)

@auth.route('/auth', methods=['GET', 'POST'])
def auth_page():
    if request.method == 'POST':
        action = request.form.get('action')

        # ---------- LOGIN ----------
        if action == 'login':
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '')

            user = User.query.filter_by(email=email).first()

            if not user:
                flash('Account does not exist.', 'danger')
                return redirect(url_for('auth.auth_page'))

            if not check_password_hash(user.password, password):
                flash('Incorrect password.', 'danger')
                return redirect(url_for('auth.auth_page'))
            
            
            login_user(user, remember=True)
            flash('Logged in successfully!', 'success')
            return redirect(url_for('views.home'))

        # ---------- SIGN UP ----------
        if action == 'signup':
            fullname = request.form.get('Fullname', '').strip()
            grade = request.form.get('grade', '').strip()
            username = request.form.get('username', '').strip()
            email = request.form.get('email', '').strip()
            password = request.form.get('password1', '')
            confirm = request.form.get('password2', '')

            if not all([fullname, grade, username, email, password, confirm]):
                flash('Please fill all fields.', 'warning')
                return redirect(url_for('auth.auth_page'))

            if User.query.filter_by(email=email).first():
                flash('Email already exists.', 'danger')
                return redirect(url_for('auth.auth_page'))

            if User.query.filter_by(username=username).first():
                flash('Username already exists.', 'danger')
                return redirect(url_for('auth.auth_page'))

            if password != confirm:
                flash('Passwords do not match.', 'danger')
                return redirect(url_for('auth.auth_page'))

            new_user = User(
                email=email,
                fullname=fullname,
                grade=grade,
                username=username,
                password=generate_password_hash(password, method='pbkdf2:sha256')
            )

            try:
                db.session.add(new_user)
                db.session.commit()

            except IntegrityError:
                db.session.rollback()
                flash('Username or email already taken.', 'danger')
                return redirect(url_for('auth.auth_page'))

            login_user(new_user, remember=True)
            flash('Account created successfully!', 'success')
            new_user = User.query.filter_by(email=email).first()
            return redirect(url_for('views.home'))

    return render_template('pages/auth_page.html')


@auth.route('/Logout')
@login_required
def Logout():
    logout_user()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('auth.auth_page'))



@auth.route('/settings')
@login_required 
def settings():
    return render_template('pages/settings.html')

@auth.route('/checkout')
def checkout():
    return render_template('pages/checkout.html')

@auth.route('/bills')
def bills():
    return render_template('pages/bills.html')

@auth.route('/debug-auth')
def debug_auth():
    return {
        "authenticated": current_user.is_authenticated,
        "user_id": current_user.get_id()
    }
