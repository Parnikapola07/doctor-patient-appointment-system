
from flask import Flask, render_template , session, redirect, url_for
from cofigurations import Config
from models import db, Admin
from routes.admin_route import admin_bp
from routes.patient_route import patient_bp
from routes.doctor_route import doctor_bp

def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Register blueprints (routes)
    app.register_blueprint(admin_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(doctor_bp)

    # Home page
    @app.route("/")
    def home():
        return render_template("index.html", header_mode="center-header")

    
    # Logout route
    @app.route("/logout")
    def logout():
        session.clear()   # removes admin / patient / doctor session
        return redirect(url_for("home"))

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

        # Create default admin if not exists
        if not Admin.query.first():
            admin = Admin(username="admin", password="admin123")
            db.session.add(admin)
            db.session.commit()

    app.run(debug=True)
