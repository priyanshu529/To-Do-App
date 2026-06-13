from flask import Blueprint, render_template, request, redirect, url_for, flash, session

auth_bp = Blueprint('auth', __name__)

user_credential = {
    'username': 'admin',
    'password': 'admin123'
}

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']  # Fixed: was 'Password' (case mismatch)

        if username == user_credential['username'] and password == user_credential['password']:
            flash('Login successful!', 'success')
            session['user'] = username  # Fixed: was 'username', but views check 'user'
            return redirect(url_for('tasks.view_tasks'))  # Fixed: missing return redirect
        else:
            flash('Invalid credentials. Please try again.', 'danger')
            return redirect(url_for('auth.login'))

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)  # Fixed: key was 'username'
    flash('Logged out successfully.', 'info')
    return redirect(url_for('auth.login'))
