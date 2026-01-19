from flask import Blueprint, render_template, request, redirect, session
from models import db, Admin, Patient, Doctor

admin_bp = Blueprint("admin", __name__)

# ---------------- ADMIN LOGIN ----------------
@admin_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        admin = Admin.query.filter_by(
            username=request.form["username"],
            password=request.form["password"]
        ).first()

        if admin:
            session["admin"] = True
            return redirect("/admin/dashboard")

    return render_template("admin_login.html")


# ---------------- ADMIN DASHBOARD ----------------
@admin_bp.route("/admin/dashboard")
def admin_dashboard():
    if "admin" not in session:
        return redirect("/admin/login")

    patients = Patient.query.all()
    doctors = Doctor.query.all()

    return render_template(
        "admin_dashboard.html",
        patients=patients,
        doctors=doctors,
        header_mode="dashboard-header"
    )


# ---------------- APPROVE USER ----------------
@admin_bp.route("/admin/approve/<role>/<int:id>")
def approve_user(role, id):
    if "admin" not in session:
        return redirect("/admin/login")

    if role == "patient":
        user = Patient.query.get(id)
    else:
        user = Doctor.query.get(id)

    user.approved = True
    db.session.commit()

    return redirect("/admin/dashboard")


# ---------------- DELETE USER ----------------
@admin_bp.route("/admin/delete/<role>/<int:id>")
def delete_user(role, id):
    if "admin" not in session:
        return redirect("/admin/login")

    if role == "patient":
        user = Patient.query.get(id)
    else:
        user = Doctor.query.get(id)

    db.session.delete(user)
    db.session.commit()

    return redirect("/admin/dashboard")
