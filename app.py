from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

import pandas as pd
import joblib

from functools import wraps
from werkzeug.security import check_password_hash

from database import (
    init_database,
    create_user,
    get_user_by_username,
    get_user_by_id,
    save_prediction,
    get_user_predictions,
    get_prediction_count,
    get_latest_prediction,
    delete_prediction
)


# --------------------------------------------------
# Flask Configuration
# --------------------------------------------------

app = Flask(__name__)

# Change this to a long random value before deployment
app.secret_key = "car-price-prediction-secret-key-2026"


# --------------------------------------------------
# Initialize Database
# --------------------------------------------------

init_database()


# --------------------------------------------------
# Load Machine Learning Model
# --------------------------------------------------

model = joblib.load("model.pkl")
encoders = joblib.load("encoder.pkl")


# --------------------------------------------------
# Login Required Decorator
# --------------------------------------------------

def login_required(function):

    @wraps(function)
    def decorated_function(*args, **kwargs):

        if "user_id" not in session:
            flash("Please login to continue.", "warning")
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return decorated_function


# --------------------------------------------------
# Home
# --------------------------------------------------

@app.route("/")
def home():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# --------------------------------------------------
# Register
# --------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Validate empty fields
        if not name or not email or not username or not password:

            flash("Please fill in all fields.", "danger")
            return render_template("register.html")

        # Validate password
        if len(password) < 6:

            flash(
                "Password must contain at least 6 characters.",
                "danger"
            )

            return render_template("register.html")

        # Confirm password
        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "danger"
            )

            return render_template("register.html")

        # Create account
        created = create_user(
            name,
            email,
            username,
            password
        )

        if not created:

            flash(
                "Username or email already exists.",
                "danger"
            )

            return render_template("register.html")

        flash(
            "Registration successful! Please login.",
            "success"
        )

        return redirect(url_for("login"))

    return render_template("register.html")


# --------------------------------------------------
# Login
# --------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = get_user_by_username(username)

        if user and check_password_hash(
            user["password"],
            password
        ):

            # Clear old session
            session.clear()

            # Store logged-in user
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["name"] = user["name"]

            flash(
                f"Welcome back, {user['name']}!",
                "success"
            )

            return redirect(url_for("dashboard"))

        flash(
            "Invalid username or password.",
            "danger"
        )

    return render_template("login.html")


# --------------------------------------------------
# Logout
# --------------------------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out successfully.",
        "success"
    )

    return redirect(url_for("login"))


# --------------------------------------------------
# Dashboard
# --------------------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():

    user_id = session["user_id"]

    user = get_user_by_id(user_id)

    total_predictions = get_prediction_count(user_id)

    latest_prediction = get_latest_prediction(user_id)

    predictions = get_user_predictions(user_id)

    return render_template(
        "dashboard.html",
        user=user,
        total_predictions=total_predictions,
        latest_prediction=latest_prediction,
        predictions=predictions
    )


# --------------------------------------------------
# Prediction
# --------------------------------------------------

@app.route("/predict", methods=["GET", "POST"])
@login_required
def predict():

    prediction = None

    if request.method == "POST":

        try:

            # -----------------------------
            # Get form values
            # -----------------------------

            year = int(
                request.form.get("year")
            )

            present_price = float(
                request.form.get("present_price")
            )

            driven_kms = float(
                request.form.get("kms_driven")
            )

            fuel = request.form.get("fuel_type")

            seller = request.form.get("seller_type")

            transmission = request.form.get("transmission")

            owner = int(
                request.form.get("owner")
            )

            # -----------------------------
            # Encode categorical values
            # -----------------------------

            fuel_encoded = encoders["Fuel_Type"].transform(
                [fuel]
            )[0]

            seller_encoded = encoders["Selling_type"].transform(
                [seller]
            )[0]

            transmission_encoded = encoders["Transmission"].transform(
                [transmission]
            )[0]

            # -----------------------------
            # Create model input
            # -----------------------------

            input_data = pd.DataFrame([{

                "Year": year,

                "Present_Price": present_price,

                "Driven_kms": driven_kms,

                "Fuel_Type": fuel_encoded,

                "Selling_type": seller_encoded,

                "Transmission": transmission_encoded,

                "Owner": owner

            }])

            # -----------------------------
            # Prediction
            # -----------------------------

            predicted_value = model.predict(
                input_data
            )[0]

            # Avoid negative price
            predicted_value = max(
                0,
                float(predicted_value)
            )

            prediction = round(
                predicted_value,
                2
            )

            # -----------------------------
            # Save prediction
            # -----------------------------

            save_prediction(

                user_id=session["user_id"],

                year=year,

                present_price=present_price,

                driven_kms=driven_kms,

                fuel_type=fuel,

                selling_type=seller,

                transmission=transmission,

                owner=owner,

                predicted_price=prediction

            )

            flash(
                "Price predicted successfully!",
                "success"
            )

        except Exception as error:

            print("Prediction Error:", error)

            flash(
                "Unable to make prediction. Please check your inputs.",
                "danger"
            )

    return render_template(
        "predict.html",
        prediction=prediction
    )


# --------------------------------------------------
# Profile
# --------------------------------------------------

@app.route("/profile")
@login_required
def profile():

    user_id = session["user_id"]

    user = get_user_by_id(user_id)

    total_predictions = get_prediction_count(
        user_id
    )

    return render_template(
        "profile.html",
        user=user,
        total_predictions=total_predictions
    )


# --------------------------------------------------
# Prediction History
# --------------------------------------------------

@app.route("/history")
@login_required
def history():

    user_id = session["user_id"]

    predictions = get_user_predictions(
        user_id
    )

    return render_template(
        "history.html",
        predictions=predictions
    )

# --------------------------------------------------
# Delete Prediction
# --------------------------------------------------

@app.route("/delete_prediction/<int:prediction_id>", methods=["POST"])
@login_required
def delete_prediction_route(prediction_id):

    user_id = session["user_id"]

    deleted = delete_prediction(
        prediction_id,
        user_id
    )

    if deleted:

        flash(
            "Prediction deleted successfully.",
            "success"
        )

    else:

        flash(
            "Prediction not found or access denied.",
            "danger"
        )

    return redirect(url_for("history"))


# --------------------------------------------------
# Run Application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )