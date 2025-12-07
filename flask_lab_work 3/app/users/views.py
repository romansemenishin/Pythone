from flask import Blueprint, render_template, request, url_for, redirect

# Створюємо Blueprint
users_bp = Blueprint('users', __name__, template_folder='templates')

@users_bp.route("/hi/<string:name>")
def greetings(name):
    name = name.upper()
    age = request.args.get("age", None, int)
    return render_template("users/hi.html", name=name, age=age)

@users_bp.route("/admin")
def admin():
    # Перенаправлення на сторінку greetings
    return redirect(url_for("users.greetings", name="administrator", age=45))