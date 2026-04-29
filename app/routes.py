from flask import Blueprint, render_template, request, redirect, session, send_file
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from app.models import User
from app import db
from flask import send_file
from app.services.ats_engine import analyze_resume
from app.services.resume_generator import generate_ai_resume, rewrite_resume_ai, export_pdf_resume
import os
import io

main = Blueprint("main", __name__)

LAST_TEXT = ""


@main.route("/")
def login_page():
    return render_template("login.html")


@main.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        user = User(email=email, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect("/")

    return render_template("signup.html")


@main.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    user = User.query.filter_by(email=email).first()

    if user and check_password_hash(user.password, password):
        session["user_email"] = user.email
        return redirect("/dashboard")

    return "Invalid login"

@main.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@main.route("/dashboard")
def dashboard():
    if "user_email" not in session:
        return redirect("/")

    chart_values = [72, 81, 88, 92]
    labels = ["Keywords", "Format", "Skills", "Projects"]

    return render_template(
        "dashboard.html",
        chart_values=chart_values,
        labels=labels,
        email=session["user_email"]
    )

@main.route("/upload", methods=["GET", "POST"])
def upload():
    global LAST_TEXT

    if request.method == "GET":
        return render_template("upload.html")

    file = request.files.get("resume")

    if not file or file.filename == "":
        return render_template(
            "upload.html",
            error="Please select a file"
        )

    os.makedirs("uploads", exist_ok=True)

    filename = secure_filename(file.filename)
    filepath = os.path.join("uploads", filename)

    file.save(filepath)

    score, feedback, text = analyze_resume(filepath)
    LAST_TEXT = text

    return render_template(
        "result.html",
        score=score,
        feedback=feedback
    )


@main.route("/generate")
def generate_resume():
    global LAST_TEXT

    generated = rewrite_resume_ai(LAST_TEXT)

    session["generated_resume"] = generated

    return render_template(
        "generated_resume.html",
        content=generated
    )

@main.route("/download-pdf")
def download_pdf():
    content = session.get("generated_resume")

    if not content:
        return "No resume available for download"

    filepath = export_pdf_resume(content)

    return send_file(
        filepath,
        as_attachment=True,
        download_name="AI_Generated_Resume.pdf"
    )
