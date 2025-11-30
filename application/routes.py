from flask import current_app as app , jsonify
from flask_security import auth_required, roles_required,current_user

@app.route('/admin')
@auth_required('token') #Authentication required
@roles_required('admin')# Authorization required
def admin_home():
    return {
        "message": "Welcome to the admin dashboard."
    }

@app.route('/user')
@auth_required('token') #Authentication required
@roles_required('user')# Authorization required
def user_home():
    user = current_user
    return jsonify({
        "username": user.username,
        "email": user.email
    })
    