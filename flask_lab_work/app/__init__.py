from flask import Flask

app = Flask(__name__)
app.secret_key = 'very_secret_key_123' 

# Імпортуємо загальні маршрути
from app import views

# Імпортуємо та реєструємо Blueprint користувачів
from app.users.views import users_bp
app.register_blueprint(users_bp, url_prefix='/users')

# Імпортуємо та реєструємо Blueprint продуктів (це ваше завдання №5)
from app.products.views import products_bp
app.register_blueprint(products_bp, url_prefix='/products')