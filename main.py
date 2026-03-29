"""
NeXora Career Intelligence Platform - Main Application
=====================================================
Flask-based web application for AI-powered career matching and resume analysis.

Features:
- User authentication with SQLite database
- PDF resume parsing and text extraction
- Machine learning-based job recommendations
- Skills gap analysis and recommendations

Author: NeXora Team
Version: 1.0
"""

from flask import Flask, render_template, request, session, redirect, url_for
from PyPDF2 import PdfReader
import pandas as pd
import sqlite3
import hashlib
import os

# Import custom modules for ML processing
from src.load_data import load_jobs
from src.preprocessec import clean_text
from src.vectorizer import vectorize_text
from src.recommender import recommend
from src.skills import extract_skills

# ===== FLASK APP INITIALIZATION =====
app = Flask(__name__)

# Secret key for session management (use environment variable in production)
app.secret_key = os.environ.get("SECRET_KEY", "supersecretkey")

# ===== DATABASE CONFIGURATION =====
DATABASE = "users.db"


def init_db():
    """
    Initialize SQLite database with users table.
    
    Creates a users table if it doesn't exist with the following schema:
    - id: Auto-incrementing primary key
    - username: Unique username for login
    - password: Hashed password (SHA-256)
    - created_at: Timestamp of account creation
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()


def hash_password(password):
    """
    Hash password using SHA-256 for secure storage.
    
    Args:
        password (str): Plain text password
    
    Returns:
        str: Hexadecimal SHA-256 hash of the password
    
    Note: In production, consider using bcrypt or Argon2 for better security
    """
    return hashlib.sha256(password.encode()).hexdigest()


def verify_user(username, password):
    """
    Verify user credentials against the database.
    
    Args:
        username (str): Username to verify
        password (str): Plain text password to check
    
    Returns:
        bool: True if credentials are valid, False otherwise
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Query database for user's hashed password
    cursor.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    conn.close()
    
    # Compare hashed passwords if user exists
    if result:
        stored_password = result[0]
        return stored_password == hash_password(password)
    return False


def create_user(username, password):
    """
    Create a new user account in the database.
    
    Args:
        username (str): Desired username
        password (str): Plain text password (will be hashed)
    
    Returns:
        bool: True if user created successfully, False if username already exists
    """
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Insert new user with hashed password
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hash_password(password))
        )
        
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        # Username already exists (UNIQUE constraint violation)
        return False


def user_exists(username):
    """
    Check if a username already exists in the database.
    
    Args:
        username (str): Username to check
    
    Returns:
        bool: True if username exists, False otherwise
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    
    conn.close()
    return result is not None


# ===== APPLICATION INITIALIZATION =====
# Initialize database on startup
init_db()

# Load jobs dataset from CSV file
jobs = load_jobs("data/jobs.csv")


def extract_text_from_pdf(pdf_file):
    """
    Extract text content from uploaded PDF file.
    
    Uses PyPDF2 to parse PDF and extract text from all pages.
    
    Args:
        pdf_file: FileStorage object from Flask request.files
    
    Returns:
        str: Extracted text from PDF, or empty string if extraction fails
    
    Note: PDF extraction quality depends on how the PDF was created.
          Scanned PDFs (images) won't work without OCR.
    """
    try:
        reader = PdfReader(pdf_file)
        text = ""
        
        # Extract text from each page
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
        
        return text.strip()
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""


# ===== ROUTE: LOGIN PAGE =====
@app.route("/login", methods=["GET", "POST"])
def login():
    """
    Handle user login authentication.
    
    GET: Display login form
    POST: Process login credentials and create session
    
    Returns:
        Rendered login.html template or redirect to index on success
    """
    # If user is already logged in, redirect to main page
    if "user" in session:
        return redirect(url_for("index"))
    
    if request.method == "POST":
        # Get form data
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        # Validate input
        if not username or not password:
            return render_template(
                "login.html",
                error="Username and password are required"
            )

        # Verify credentials against database
        if verify_user(username, password):
            # Create user session
            session["user"] = username
            return redirect(url_for("index"))

        # Invalid credentials
        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    # GET request - show login form
    return render_template("login.html")


# ===== ROUTE: REGISTRATION PAGE =====
@app.route("/register", methods=["GET", "POST"])
def register():
    """
    Handle new user registration.
    
    GET: Display registration form
    POST: Create new user account with validation
    
    Returns:
        Rendered register.html template with success/error messages
    """
    # If user is already logged in, redirect to main page
    if "user" in session:
        return redirect(url_for("index"))
    
    if request.method == "POST":
        # Get form data
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        # Validate input presence
        if not username or not password:
            return render_template(
                "register.html", 
                error="All fields are required"
            )

        # Validate username length
        if len(username) < 3:
            return render_template(
                "register.html",
                error="Username must be at least 3 characters long"
            )

        # Validate password strength
        if len(password) < 6:
            return render_template(
                "register.html",
                error="Password must be at least 6 characters long"
            )

        # Check if username already exists
        if user_exists(username):
            return render_template(
                "register.html",
                error="Username already exists. Please choose another one."
            )

        # Create new user account
        if create_user(username, password):
            return render_template(
                "register.html",
                success="Registration successful! You can now log in."
            )
        else:
            return render_template(
                "register.html",
                error="Registration failed. Please try again."
            )

    # GET request - show registration form
    return render_template("register.html")


# ===== ROUTE: MAIN PAGE (RESUME UPLOAD) =====
@app.route("/", methods=["GET", "POST"])
def index():
    """
    Main application page for resume upload and analysis.
    
    GET: Display resume upload form
    POST: Process resume (text or PDF) and generate job recommendations
    
    Protected route - requires user login
    
    Returns:
        Rendered index.html template or redirect to results
    """
    # Protect page - login required
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        # Get resume input (either text or PDF)
        resume_text = request.form.get("resume", "").strip()
        pdf_file = request.files.get("resume_pdf")

        # Check if PDF was uploaded
        if pdf_file and pdf_file.filename and pdf_file.filename.endswith(".pdf"):
            extracted_text = extract_text_from_pdf(pdf_file)
            
            if extracted_text:
                resume_text = extracted_text
            else:
                return render_template(
                    "index.html",
                    error="Failed to extract text from PDF. Please try again or paste your resume text.",
                    username=session.get("user")
                )

        # Validate that some input was provided
        if not resume_text:
            return render_template(
                "index.html",
                error="Please enter at least 30 words or upload a PDF resume",
                username=session.get("user")
            )

        # Validate minimum word count (ensures meaningful analysis)
        word_count = len(resume_text.split())
        if word_count < 30:
            return render_template(
                "index.html",
                error=f"Your resume has only {word_count} words. Please enter at least 30 words or upload a PDF resume.",
                username=session.get("user")
            )

        try:
            # ===== MACHINE LEARNING PROCESSING =====
            
            # Step 1: Clean and preprocess resume text
            resume_clean = clean_text(resume_text)

            # Step 2: Prepare job descriptions for comparison
            job_texts = jobs["combined"].apply(clean_text).tolist()

            # Step 3: Convert all texts to TF-IDF vectors
            # First vector is resume, rest are job descriptions
            vectors, _ = vectorize_text([resume_clean] + job_texts)

            # Step 4: Calculate similarity scores between resume and all jobs
            scores = recommend(vectors[0:1], vectors[1:])[0]

            # Step 5: Get top 3 best matching jobs
            top_indices = scores.argsort()[::-1][:3]

            # Step 6: Extract skills from resume for gap analysis
            resume_skills = extract_skills(resume_clean)

            # ===== BUILD RESULTS =====
            result = []
            for i in top_indices:
                job_row = jobs.iloc[i]
                job_title = job_row["job_title"]
                job_category = job_row.get("category", "N/A")

                # Extract required skills from job description
                job_skills = extract_skills(clean_text(job_row["combined"]))

                # Calculate missing skills (skills gap)
                missing_skills = list(job_skills - resume_skills)

                # Build result object for template
                result.append({
                    "job_title": job_title,
                    "category": job_category,
                    "score": round(scores[i] * 100),  # Convert to percentage
                    "missing_skills": missing_skills
                })

            # Render results page with recommendations
            return render_template(
                "result.html", 
                result=result, 
                username=session.get("user")
            )

        except Exception as e:
            # Log error and show user-friendly message
            print(f"Error processing resume: {e}")
            return render_template(
                "index.html",
                error="An error occurred while processing your resume. Please try again.",
                username=session.get("user")
            )

    # GET request - show resume upload form
    return render_template("index.html", username=session.get("user"))


# ===== ROUTE: LOGOUT =====
@app.route("/logout")
def logout():
    """
    Handle user logout.
    
    Clears user session and redirects to login page.
    
    Returns:
        Redirect to login page
    """
    session.pop("user", None)
    return redirect(url_for("login"))


# ===== APPLICATION ENTRY POINT =====
if __name__ == "__main__":
    # Run Flask development server
    # Set debug=False in production
    app.run(debug=True)