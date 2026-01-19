from flask import Blueprint, render_template, request, redirect, session
from datetime import date , datetime
from models import db, Patient, Doctor, Appointment

patient_bp = Blueprint("patient", __name__)

# ---------------- PATIENT REGISTER ----------------
@patient_bp.route("/patient/register", methods=["GET", "POST"])
def patient_register():
    if request.method == "POST":
        password = request.form["password"]

        if len(password) < 8 or not password.isalnum():
            return "Password must be at least 8 characters and alphanumeric"

        patient = Patient(
            first_name=request.form["first_name"],
            last_name=request.form["last_name"],
            date_of_birth=datetime.strptime(
                request.form["date_of_birth"],
                "%Y-%m-%d"
            ).date(),
            phone_number=request.form["phone_number"],
            address=request.form["address"],
            password=password
        )

        db.session.add(patient)
        db.session.commit()

        return redirect("/")

    return render_template("patient_register.html")


# ---------------- PATIENT LOGIN ----------------
@patient_bp.route("/patient/login", methods=["GET", "POST"])
def patient_login():
    if request.method == "POST":
        patient = Patient.query.filter_by(
            phone_number=request.form["phone_number"],
            password=request.form["password"],
            approved=True
        ).first()

        if patient:
            session["patient_id"] = patient.id
            return redirect("/patient/dashboard")

    return render_template("patient_login.html", header_mode="center-header")



# ---------------- PATIENT DASHBOARD ----------------
@patient_bp.route("/patient/dashboard", methods=["GET", "POST"])
def patient_dashboard():
    if "patient_id" not in session:
        return redirect("/patient/login")

    if request.method == "POST":
        appt_date = request.form["appointment_date"]

        if appt_date < str(date.today()):
            return "Cannot book appointment on past dates"

        appointment = Appointment(
            appointment_date=datetime.strptime(
                request.form["appointment_date"],
                "%Y-%m-%d"
            ).date(),
            patient_id=session["patient_id"],
            doctor_id=request.form["doctor_id"]
        )

        db.session.add(appointment)
        db.session.commit()

    doctors = Doctor.query.filter_by(approved=True).all()
    appointments = Appointment.query.filter_by(
        patient_id=session["patient_id"]
    ).all()

    return render_template(
    "patient_dashboard.html",
    doctors=doctors,
    appointments=appointments,
    header_mode="dashboard-header"
)



# ---------------- PATIENT UPDATE PROFILE ----------------
@patient_bp.route("/patient/update", methods=["GET", "POST"])
def patient_update():
    if "patient_id" not in session:
        return redirect("/patient/login")

    patient = Patient.query.get(session["patient_id"])

    if request.method == "POST":
        patient.first_name = request.form["first_name"]
        patient.last_name = request.form["last_name"]
        patient.date_of_birth = datetime.strptime(
            request.form["date_of_birth"],
            "%Y-%m-%d"
        ).date()
        patient.phone_number = request.form["phone_number"]
        patient.address = request.form["address"]

        db.session.commit()
        return redirect("/patient/dashboard")

    return render_template("patient_update.html", patient=patient)
