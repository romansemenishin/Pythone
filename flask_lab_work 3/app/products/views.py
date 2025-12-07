from flask import Blueprint, render_template

# Створюємо Blueprint для продуктів
products_bp = Blueprint('products', __name__, template_folder='templates')

@products_bp.route('/all')
def show_products():
    # Просто передамо список товарів у шаблон
    items = ["Python Book", "Laptop", "Coffee"]
    return render_template("products/all.html", products=items)