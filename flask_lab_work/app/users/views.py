from flask import Blueprint, render_template, request, redirect, url_for, session, flash, make_response

users_bp = Blueprint('users', __name__, template_folder='templates')

# --- ЗАВДАННЯ 1: Авторизація ---

@users_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Проста перевірка (заглушка) 
        if username == 'user1' and password == '12345':
            session['username'] = username  # Записуємо в сесію
            flash('Ви успішно увійшли!', 'success')
            return redirect(url_for('users.profile'))
        else:
            flash('Невірний логін або пароль!', 'danger') 

    return render_template('users/login.html')

@users_bp.route('/logout')
def logout():
    session.pop('username', None) # Видаляємо з сесії
    flash('Ви вийшли з системи.', 'info')
    return redirect(url_for('users.login'))

@users_bp.route('/profile')
def profile():
    if 'username' not in session: # Захист сторінки 
        flash('Будь ласка, увійдіть спочатку.', 'warning')
        return redirect(url_for('users.login'))
    
    # Передаємо куки на сторінку 
    return render_template('users/profile.html', cookies=request.cookies)


# --- ЗАВДАННЯ 2: Куки (Cookies) ---

@users_bp.route('/add_cookie', methods=['POST'])
def add_cookie():
    key = request.form.get('key')
    value = request.form.get('value')
    age = request.form.get('age')

    resp = make_response(redirect(url_for('users.profile')))
    resp.set_cookie(key, value, max_age=int(age)) # Встановлюємо куку 
    flash(f'Кука {key} додана!', 'success')
    return resp

@users_bp.route('/delete_cookie', methods=['POST'])
def delete_cookie():
    key = request.form.get('key')
    
    resp = make_response(redirect(url_for('users.profile')))
    resp.set_cookie(key, '', expires=0) # Видаляємо куку (термін = 0)
    flash(f'Кука {key} видалена!', 'warning')
    return resp

@users_bp.route('/delete_all_cookies')
def delete_all_cookies():
    resp = make_response(redirect(url_for('users.profile')))
    # Проходимось по всіх куках і видаляємо
    for key in request.cookies:
        if key != 'session': # Сесію не чіпаємо!
            resp.set_cookie(key, '', expires=0)
    flash('Всі куки видалено!', 'danger')
    return resp


# --- ЗАВДАННЯ 3: Зміна теми ---

@users_bp.route('/change_theme/<theme>')
def change_theme(theme):
    session['theme'] = theme # Зберігаємо вибір у сесії (можна і в куках)
    flash(f'Тему змінено на {theme}', 'info')
    return redirect(url_for('users.profile'))