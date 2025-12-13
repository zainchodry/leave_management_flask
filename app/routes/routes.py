from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import *
from app.forms import *
from werkzeug.security import generate_password_hash, check_password_hash
from app.extenshions import *
from flask_login import login_required, current_user
from datetime import datetime

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "manager":
        pending = Leave.query.filter_by(status="Pending").count()
        return render_template("dashboard.html", pending_count=pending)

    leaves = Leave.query.filter_by(user_id=current_user.id).all()
    return render_template("dashboard.html", leaves=leaves)

@main.route("/apply", methods=["GET","POST"])
@login_required
def apply_leave():
    form = LeaveForm()
    if form.validate_on_submit():
        leave = Leave(
            user_id=current_user.id,
            leave_type=form.leave_type.data,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            reason=form.reason.data
        )
        db.session.add(leave)
        db.session.commit()
        flash("Leave applied!", "success")
        return redirect(url_for("main.dashboard"))
    return render_template("apply_leave.html", form=form)

@main.route("/leaves")
@login_required
def leave_list():
    if current_user.role == "manager":
        leaves = Leave.query.all()
    else:
        leaves = Leave.query.filter_by(user_id=current_user.id).all()

    return render_template("leave_list.html", leaves=leaves)

@main.route("/approve/<int:id>")
@login_required
def approve(id):
    if current_user.role not in ["manager", "HR"]:
        flash("Unauthorized!", "danger")
        return redirect(url_for("main.leave_list"))

    leave = Leave.query.get_or_404(id)
    leave.status = "Approved"
    leave.reviewed_at = datetime.utcnow()
    leave.reviewer_id = current_user.id
    db.session.commit()
    flash("Leave approved!", "success")
    return redirect(url_for("main.leave_list"))

@main.route("/reject/<int:id>")
@login_required
def reject(id):
    if current_user.role not in ["manager", "HR"]:
        flash("Unauthorized!", "danger")
        return redirect(url_for("main.leave_list"))

    leave = Leave.query.get_or_404(id)
    leave.status = "Rejected"
    leave.reviewed_at = datetime.utcnow()
    leave.reviewer_id = current_user.id
    db.session.commit()
    flash("Leave rejected!", "danger")
    return redirect(url_for("main.leave_list"))

@main.route("/profile")
@login_required
def profile():
    return render_template("profile.html")
