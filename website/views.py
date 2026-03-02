from flask import Blueprint, render_template
from flask_login import login_required, current_user


views = Blueprint('views', __name__)

@views.route('/')
@login_required
def home():
    return render_template("pages/home.html", user=current_user)

@views.route('/cart')
def cart():
    return render_template('pages/cart.html')

@views.route('/menu')
def menu():
    return render_template('pages/Menu.html')

@views.route('/contact')
def contact():
    return render_template('pages/home.html')

@views.route('/notifications')
def notifications():
    return render_template('pages/home.html')

@views.route('/tutorials')
def tutorials():
    return render_template('pages/tutorials.html')