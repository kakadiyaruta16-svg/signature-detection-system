from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
import cv2
import numpy as np
import os
app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"

# ==========================
# Home Page
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# About Page
# ==========================
@app.route("/about")
def about():
    return render_template("about.html")


# ==========================
# Login Page
# ==========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        conn.close()

        if user:

            session["user_id"] = user["id"]
            session["user_name"] = user["firstname"] + "" + user["lastname"]

            flash("Login Successful!")

            return redirect(url_for("dashboard"))

        else:

            flash("Invalid Email or Password")

    return render_template("login.html")

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if user:

            conn.execute(
                "UPDATE users SET password=? WHERE email=?",
                (password, email)
            )

            conn.commit()
            conn.close()

            flash("Password Updated Successfully!")

            return redirect(url_for("login"))

        conn.close()

        flash("Email Not Found!")

    return render_template("forgot-password.html")


# ==========================
# Register Page
# ==========================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        firstname = request.form["firstname"]
        lastname = request.form["lastname"]
        email = request.form["email"]
        mobile = request.form["mobile"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Check password match
        if password != confirm_password:
            flash("Passwords do not match!")
            return redirect(url_for("register"))

        conn = get_db_connection()

        # Check email already exists
        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if user:
            conn.close()
            flash("Email already registered!")
            return redirect(url_for("register"))

        # Insert new user
        conn.execute(
            """
            INSERT INTO users
            (firstname, lastname, mobile, email, password)
            VALUES (?, ?, ?, ?, ?)
            """,
            (firstname, lastname, mobile, email, password)
        )

        conn.commit()
        conn.close()

        flash("Registration Successful!")
        return redirect(url_for("login"))

    return render_template("register.html")


# ==========================
# Dashboard Page
# ==========================
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["user_name"]
    )


# ==========================
# Save Signature Page
# ==========================
@app.route("/save-signature", methods=["GET", "POST"])
def save_signature():

    print("Method:", request.method)

    if request.method == "POST":

        print("POST received")

        fullname = request.form["fullname"]
        userid = request.form["userid"]
        category = request.form["category"]
        description = request.form["description"]

        file = request.files["signature"]

        if file.filename != "":

            filename = secure_filename(file.filename)

            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

            conn = get_db_connection()

            conn.execute(
                """
                INSERT INTO signatures
                (fullname, userid, category, description, filename)
                VALUES (?, ?, ?, ?, ?)
                """,
                (fullname, userid, category, description, filename)
            )

            conn.commit()
            conn.close()

            flash("Signature Uploaded Successfully!")

            return redirect(url_for("save_signature"))

    return render_template("save-signature.html")


# ==========================
# Verify Signature Page
# ==========================
@app.route("/verify", methods=["GET", "POST"])
def verify():

    if request.method == "POST":

        userid = request.form["userid"]
        category = request.form["category"]
        file = request.files["signature"]

        conn = get_db_connection()

        saved_signature = conn.execute(
            """
            SELECT * FROM signatures
            WHERE userid=? AND category=?
            """,
            (userid, category)
        ).fetchone()

        conn.close()

        if not saved_signature:
            flash("No Saved Signature Found!")
            return redirect(url_for("verify"))

        # Save uploaded file
        filename = secure_filename(file.filename)
        uploaded_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(uploaded_path)

        # Saved signature path
        saved_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            saved_signature["filename"]
        )

        # Compare signatures
        percentage = compare_signatures(saved_path, uploaded_path)

        if percentage >= 80:
            result = "Authentic Signature"
        else:
            result = "Forged Signature"

        return render_template(
        "verify.html",
         percentage=percentage,
         result=result,
         uploaded_image=filename,
         stored_image=saved_signature["filename"]
    )

    return render_template("verify.html")


# ==========================
# Contact Page
# ==========================
@app.route("/contact")
def contact():
    return render_template("contact.html")

    
import sqlite3
from flask import request, redirect, url_for, flash

# Secret Key
app.secret_key = "signsecure123"

# ==========================
# Database Connection
# ==========================

def get_db_connection():

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row

    return conn


# ==========================
# Create Database Tables
# ==========================
def create_tables():
    

    conn = get_db_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        firstname TEXT,
        lastname TEXT,
        mobile TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS signatures(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
        userid TEXT,
        category TEXT,
        description TEXT,
        filename TEXT
    )
    """)

    conn.commit()
    conn.close()


create_tables()
@app.route("/logout")
def logout():

    session.clear()

    flash("Logged Out Successfully")

    return redirect(url_for("login"))
def create_tables():

    conn = get_db_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        firstname TEXT,
        lastname TEXT,
        mobile TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS signatures(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
        userid TEXT,
        category TEXT,
        description TEXT,
        filename TEXT
    )
    """)

    conn.commit()
    conn.close()


# ------------------------------
# AI Compare Function
# ------------------------------

def compare_signatures(img1_path, img2_path):

    img1 = cv2.imread(img1_path, 0)
    img2 = cv2.imread(img2_path, 0)

    img1 = cv2.resize(img1, (300, 150))
    img2 = cv2.resize(img2, (300, 150))

    difference = cv2.absdiff(img1, img2)

    score = 100 - (np.sum(difference) / difference.size / 255 * 100)

    return round(score, 2)
# ==========================
# Run Flask App
# ==========================
create_tables()

if __name__ == "__main__":
    app.run(debug=True)
