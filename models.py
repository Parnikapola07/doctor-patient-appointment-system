from flask_sqlalchemy import SQLAlchemy 

db = SQLAlchemy() 

# admin table
class Admin(db.Model) :
    id = db.Column(db.Integer , primary_key = True)
    username = db.Column(db.String ,unique = True , nullable = False)
    password = db.Column(db.String , nullable = False) 

# patient table

class Patient(db.Model) :
    id = db.Column(db.Integer, primary_key = True) 
    first_name = db.Column(db.String, nullable = False) 
    last_name = db.Column(db.String , nullable = False) 
    date_of_birth = db.Column(db.DateTime , nullable = False) 
    phone_number = db.Column(db.Integer , nullable = False , unique = True)
    address = db.Column(db.String , nullable = False) 
    password = db.Column(db.String , nullable = False)
    approved = db.Column(db.Boolean, default=False) 

# doctor table 
class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key = True) 
    first_name = db.Column(db.String, nullable = False) 
    last_name = db.Column(db.String , nullable = False) 
    date_of_birth = db.Column(db.DateTime , nullable = False) 
    phone_number = db.Column(db.Integer , nullable = False , unique = True)
    address = db.Column(db.String , nullable = False) 
    doctor_id = db.Column(db.String , nullable = False , unique = True)
    speciality = db.Column(db.String , nullable = False)
    password = db.Column(db.String , nullable = False)
    approved = db.Column(db.Boolean, default=False) 

# appointment table
class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key = True) 
    appointment_date = db.Column(db.DateTime , nullable = False)
    status = db.Column(db.String , nullable = False , default='Pending')
    patient_id = db.Column(db.Integer , db.ForeignKey('patient.id') , nullable = False)
    doctor_id = db.Column(db.Integer , db.ForeignKey('doctor.id') , nullable = False)
    
    
    
    
    

