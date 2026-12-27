from flask import Flask, render_template, request, flash, redirect, url_for, send_from_directory
import os
import re

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# Portfolio data — edit this to personalize
data = {
    "name": "Jaydeep",
    "title": "Python Developer & Problem Solver",
    # Roles that cycle in the hero typing animation
    "roles": [
        "Python Developer",
        "Flask & Django Builder",
        "Problem Solver",
        "Open Source Enthusiast",
    ],
    "about": (
        "I'm a passionate developer who loves building clean, efficient applications. "
        "I enjoy working with Python, web technologies, and turning ideas into real products."
    ),
    "skills": [
        {"name": "Python", "level": 90},
        {"name": "Flask / Django", "level": 80},
        {"name": "HTML & CSS", "level": 75},
        {"name": "SQL / Databases", "level": 70},
        {"name": "JavaScript", "level": 65},
        {"name": "Git & GitHub", "level": 80},
    ],
    "projects": [
        {
            "title": "Project One",
            "description": "A web app built with Flask that solves a real-world problem.",
            "tech": ["Python", "Flask", "SQLite"],
            "link": "#",
        },
        {
            "title": "Project Two",
            "description": "A data analysis tool that processes and visualizes large datasets.",
            "tech": ["Python", "Pandas", "Matplotlib"],
            "link": "#",
        },
        {
            "title": "Project Three",
            "description": "An automation script that saves hours of manual work every week.",
            "tech": ["Python", "Selenium", "BeautifulSoup"],
            "link": "#",
        },
    ],
    "contact": {
        "email": "jaydipjejariya07@gmail.com",
        "github": "https://github.com/jaydeepjejariya",
        "linkedin": "https://www.linkedin.com/in/jaydip-jejariya-b22320378?utm_source=share_via&utm_content=profile&utm_medium=member_android",
    },
}


@app.route("/")
def index():
    return render_template("index.html", **data)


@app.route("/resume")
def resume():
    """Serve resume PDF from the static folder."""
    resume_path = os.path.join(app.static_folder, "files")
    filename = "resume.pdf"
    if os.path.exists(os.path.join(resume_path, filename)):
        return send_from_directory(resume_path, filename, as_attachment=True)
    flash("Resume is not available yet. Check back soon!", "warning")
    return redirect(url_for("index") + "#about")


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html", name=data["name"]), 404


@app.route("/contact", methods=["POST"])
def contact():
    name    = request.form.get("name", "").strip()
    email   = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    # Basic validation
    if not name or not email or not message:
        flash("All fields are required.", "danger")
        return redirect(url_for("index") + "#contact")

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        flash("Please enter a valid email address.", "danger")
        return redirect(url_for("index") + "#contact")

    # In production, replace this with an email sender (e.g. smtplib or SendGrid)
    print(f"\n📬 New message from {name} <{email}>:\n{message}\n")

    flash(f"Thanks {name}! Your message has been received.", "success")
    return redirect(url_for("index") + "#contact")


if __name__ == "__main__":
    app.run(debug=True)
