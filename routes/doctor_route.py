from flask import Blueprint, render_template, request, redirect, session
from datetime import datetime, date
from models import db, Doctor, Appointment, Patient

doctor_bp = Blueprint("doctor", __name__)

# ---------------- DOCTOR REGISTER ----------------
@doctor_bp.route("/doctor/register", methods=["GET", "POST"])
def doctor_register():
    if request.method == "POST":
        doctor = Doctor(
            first_name=request.form["first_name"],
            last_name=request.form["last_name"],
           date_of_birth=datetime.strptime(
                request.form["date_of_birth"],
                "%Y-%m-%d"
            ).date(),
            phone_number=request.form["phone_number"],
            address=request.form["address"],
            doctor_id=request.form["doctor_id"],
            speciality=request.form["speciality"],
            password=request.form["password"]
        )

        db.session.add(doctor)
        db.session.commit()

        return redirect("/")

    return render_template("doctor_register.html")


# ---------------- DOCTOR LOGIN ----------------
@doctor_bp.route("/doctor/login", methods=["GET", "POST"])
def doctor_login():
    if request.method == "POST":
        doctor = Doctor.query.filter_by(
            phone_number=request.form["phone_number"],
            password=request.form["password"],
            approved=True
        ).first()

        if doctor:
            session["doctor_id"] = doctor.id
            return redirect("/doctor/dashboard")

    return render_template("doctor_login.html")


# ---------------- DOCTOR DASHBOARD ----------------
@doctor_bp.route("/doctor/dashboard")
def doctor_dashboard():
    if "doctor_id" not in session:
        return redirect("/doctor/login")

    # Pending appointment requests
    pending_appointments = Appointment.query.filter_by(
        doctor_id=session["doctor_id"],
        status="Pending"
    ).order_by(Appointment.appointment_date).all()

    # Approved (fixed) appointments
    approved_appointments = Appointment.query.filter_by(
        doctor_id=session["doctor_id"],
        status="Approved"
    ).order_by(Appointment.appointment_date).all()

    return render_template(
    "doctor_dashboard.html",
    pending_appointments=pending_appointments,
    approved_appointments=approved_appointments,
    header_mode="dashboard-header"
)



# ---------------- APPROVE / REJECT APPOINTMENT ----------------
@doctor_bp.route("/doctor/appointment/<action>/<int:id>")
def appointment_action(action, id):
    if "doctor_id" not in session:
        return redirect("/doctor/login")

    appointment = Appointment.query.get(id)

    if action == "approve":
        appointment.status = "Approved"
    else:
        appointment.status = "Rejected"

    db.session.commit()
    return redirect("/doctor/dashboard")


# ---------------- DOCTOR UPDATE PROFILE ----------------
@doctor_bp.route("/doctor/update", methods=["GET", "POST"])
def doctor_update():
    if "doctor_id" not in session:
        return redirect("/doctor/login")

    doctor = Doctor.query.get(session["doctor_id"])

    if request.method == "POST":
        doctor.first_name = request.form["first_name"]
        doctor.last_name = request.form["last_name"]
        doctor.date_of_birth = datetime.strptime(
            request.form["date_of_birth"],
            "%Y-%m-%d"
        ).date()
        doctor.phone_number = request.form["phone_number"]
        doctor.address = request.form["address"]
        doctor.speciality = request.form["speciality"]

        db.session.commit()
        return redirect("/doctor/dashboard")

    return render_template("doctor_update.html", doctor=doctor)
