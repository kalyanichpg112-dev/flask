from flask import Flask, render_template, request, redirect, url_for, flash, make_response, session
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = "secret123"

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("home.html")

# ---------------- HELLO ROUTE ----------------
@app.route("/hello/<name>")
def hello(name):
    return f"Hello {name}, welcome to Flask!"

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")

        if not username:
            flash("Username required", "error")
            return redirect(url_for("login"))

        session["user"] = username
        flash("Login successful", "success")
        return redirect(url_for("dashboard"))

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        flash("Please login first", "error")
        return redirect(url_for("login"))

    return render_template("dashboard.html", user=session["user"])

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully", "success")
    return redirect(url_for("home"))

# ---------------- SET COOKIE ----------------
@app.route("/set-cookie")
def set_cookie():
    response = make_response("Cookie set successfully")
    response.set_cookie("course", "Flask")
    return response

# ---------------- GET COOKIE ----------------
@app.route("/get-cookie")
def get_cookie():
    course = request.cookies.get("course")
    return f"Cookie value: {course}"

# ---------------- FILE UPLOAD ----------------
@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        if "file" not in request.files:
            flash("No file part", "error")
            return redirect(request.url)

        file = request.files["file"]

        if file.filename == "":
            flash("No file selected", "error")
            return redirect(request.url)

        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        flash("File uploaded successfully", "success")
        return redirect(url_for("upload"))

    return render_template("upload.html")

# ---------------- 404 ERROR ----------------
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)


