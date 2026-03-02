from . import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash   
from datetime import datetime

class MenuItem(db.Model):
    __tablename__ = "menu_item"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    in_stock = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(255))
    date_added = db.Column(db.DateTime, default=datetime.utcnow)

    # relationships
    carts = db.relationship('Cart', backref='menu_item', lazy=True)
    orders = db.relationship('Order', backref='menu_item', lazy=True)

    def __str__(self):
        return f"<MenuItem {self.name}>"


# ======================
# USER
# ======================
class User(db.Model, UserMixin):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    username = db.Column(db.String(150), unique=True)
    fullname = db.Column(db.String(150))
    grade = db.Column(db.String(10))

    password_hash = db.Column(db.String(150))

    date_joined = db.Column(db.DateTime(), default=db.func.current_timestamp())

    # relationships
    cart_items = db.relationship('Cart', backref='user', lazy=True)
    orders = db.relationship('Order', backref='user', lazy=True)

    # password handling
    @property
    def password(self):
        raise AttributeError('Password is not readable')

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __str__(self):
        return f"<User {self.id}>"


# ======================
# CART
# ======================
class Cart(db.Model):
    __tablename__ = "cart"

    id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Integer, nullable=False)

    # FOREIGN KEYS (VERY IMPORTANT)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_item.id'), nullable=False)

    date_ordered = db.Column(db.DateTime(), default=db.func.current_timestamp())

    def __str__(self):
        return f"<Cart {self.id}>"


# ======================
# ORDER
# ======================
class Order(db.Model):
    __tablename__ = "order"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_item.id'), nullable=False)

    items = db.Column(db.Text, nullable=False)  # JSON string
    total_price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(100), nullable=False)
    payment_id = db.Column(db.String(1000), nullable=False)

    def __str__(self):
        return f"<Order {self.id}>"