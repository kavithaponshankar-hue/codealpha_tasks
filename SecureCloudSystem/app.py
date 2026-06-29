from flask import Flask, render_template, request, redirect, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

from database import get_connection
from encryption import encrypt_data, decrypt_data

app = Flask(__name__)

app.secret_key = "CloudSecurityProject"

DATABASE = "database.db"


def init_db():

    conn = sqlite3.connect(DATABASE)

    with open("schema.sql") as f:
        conn.executescript(f.read())

    conn.commit()

    conn.close()


@app.route("/")
def home():

    return redirect("/login")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]

        email = request.form["email"]

        password = generate_password_hash(request.form["password"])

        phone = encrypt_data(request.form["phone"])

        conn = get_connection()

        existing = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if existing:

            flash("Email already registered.", "danger")

            conn.close()

            return redirect("/register")

        conn.execute(
            "INSERT INTO users(name,email,password,phone) VALUES(?,?,?,?)",
            (name, email, password, phone)
        )

        conn.commit()

        conn.close()

        flash("Registration Successful.", "success")

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        conn = get_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):

            session["user"] = user["name"]

            return redirect("/dashboard")

        flash("Invalid Email or Password", "danger")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user" not in session:

        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["user"]
    )


@app.route("/logout")
def logout():

    session.clear()

    flash("Logged out successfully.", "success")

    return redirect("/login")


if __name__ == "__main__":

    if not os.path.exists(DATABASE):

        init_db()

    app.run(debug=True)