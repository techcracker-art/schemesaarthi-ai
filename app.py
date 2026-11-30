
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from database.db import (
    create_database,
    save_profile,
    get_latest_profile
)

from admin.scheme_manager import (
    add_scheme,
    get_all_schemes
)

app = Flask(__name__)

app.secret_key = "schemesaarthi-development-key"

# Initialize database
create_database()


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# ENTREPRENEUR PROFILE
@app.route("/profile", methods=["GET", "POST"])
def entrepreneur_profile():

    if request.method == "POST":

        profile_data = {
            "name": request.form.get("full_name", "").strip(),
            "age": request.form.get("age"),
            "state": request.form.get("state"),
            "district": request.form.get("district"),
            "business_name": request.form.get("business_name", "").strip(),
            "business_category": request.form.get("business_category"),
            "business_stage": request.form.get("business_stage"),
            "registration_status": request.form.get("registration_status"),
            "investment": request.form.get("investment_capacity"),
            "assistance": request.form.get("assistance_type")
        }

        try:
            save_profile(profile_data)
            flash("Your profile has been saved successfully!")
            return redirect(url_for("dashboard"))

        except Exception as error:
            print("Profile save error:", error)
            flash("Unable to save your profile.")
            return redirect(url_for("entrepreneur_profile"))

    return render_template("profile.html")


# ENTREPRENEUR DASHBOARD
@app.route("/dashboard")
def dashboard():

    profile = get_latest_profile()

    return render_template(
        "dashboard.html",
        profile=profile
    )


# ADMIN PANEL
@app.route("/admin", methods=["GET", "POST"])
def admin_panel():

    if request.method == "POST":

        scheme_data = {
            "scheme_code": request.form.get("scheme_code"),
            "scheme_name": request.form.get("scheme_name"),
            "government_level": request.form.get("government_level"),
            "state": request.form.get("state"),
            "department": request.form.get("department"),
            "sector": request.form.get("sector"),
            "description": request.form.get("description"),
            "eligibility_summary": request.form.get("eligibility_summary"),
            "benefits": request.form.get("benefits"),
            "official_info_url": request.form.get("official_info_url"),
            "application_url": request.form.get("application_url"),
            "source_name": request.form.get("source_name"),
            "source_url": request.form.get("source_url"),
            "last_verified": request.form.get("last_verified"),
            "verification_status": "Needs Review",
            "application_status": "Unknown"
        }

        success, message = add_scheme(scheme_data)

        flash(message)

        return redirect(url_for("admin_panel"))

    schemes = get_all_schemes()

    return render_template(
        "admin.html",
        schemes=schemes
    )


# ERROR HANDLING
@app.errorhandler(404)
def page_not_found(error):
    return "404 - Page Not Found", 404


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
