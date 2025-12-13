from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import *
from app.forms import *
from werkzeug.security import generate_password_hash, check_password_hash
from app.extenshions import *
from flask_login import login_user, logout_user, login_required


auth = Blueprint("auth", __name__)

@auth.route("/register", methods = ['GET', 'POST'])
def register():
    form = RegistrationForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            if User.query.filter_by(email=form.email.data).first():
                flash("Email Already Exists", "danger")
                return redirect(url_for("auth.register"))
            
            if form.password.data != form.confirm_password.data:
                flash("Password IS Not Same", "danger")
                return redirect(url_for("auth.register"))
            
            if len(form.password.data) < 6:
                flash("Password Must Be Greater Than 6 Characters", "danger")
                return redirect(url_for("auth.register"))
            
            hashed_password = generate_password_hash(form.password.data)
            user = User(
                username = form.username.data,
                email = form.email.data,
                password = hashed_password,
                role = form.role.data
            )
            db.session.add(user)
            db.session.commit()
            flash("Account Were Created Successfully", "info")
            return redirect(url_for("auth.login"))
    return render_template("register.html", form=form)

@auth.route("/login", methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash("You Logged in Successfully", "info")
            return redirect(url_for("main.dashboard"))
        flash("Invalid credentials!", "danger")
    return render_template("login.html", form=form)


@auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for("main.index"))

