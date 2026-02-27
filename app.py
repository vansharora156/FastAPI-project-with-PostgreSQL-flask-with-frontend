import os
from datetime import datetime
from typing import Optional
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_
from pydantic import BaseModel, EmailStr, Field as PydanticField, ValidationError
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "supersecretkey")

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Database Model ---
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# --- Pydantic Validation Models ---
class StudentSchema(BaseModel):
    full_name: str = PydanticField(..., min_length=2, max_length=100)
    email: EmailStr
    department: str = PydanticField(..., min_length=2)
    age: int = PydanticField(..., gt=15, lt=101)

# Initialize Database
with app.app_context():
    try:
        db.create_all()
    except Exception as e:
        print(f"Error creating database tables: {e}")

# --- Routes ---

@app.route("/")
def index():
    search = request.args.get('search', '')
    department = request.args.get('department', '')
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    query = Student.query.filter_by(is_deleted=False)
    
    if search:
        query = query.filter(or_(
            Student.full_name.ilike(f"%{search}%"),
            Student.email.ilike(f"%{search}%")
        ))
    
    if department:
        query = query.filter(Student.department == department)
        
    pagination = query.order_by(Student.created_at.desc()).paginate(page=page, per_page=per_page)
    
    return render_template(
        "index.html", 
        students=pagination.items, 
        pagination=pagination,
        search=search,
        department=department
    )

@app.route("/student/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        form_data = {
            "full_name": request.form.get("full_name"),
            "email": request.form.get("email"),
            "department": request.form.get("department"),
            "age": int(request.form.get("age") or 0),
        }
        
        # Pydantic Validation
        try:
            StudentSchema(**form_data)
        except ValidationError as e:
            for error in e.errors():
                flash(f"{error['loc'][0]}: {error['msg']}", "danger")
            return render_template("student_form.html", title="Add New Student", form_data=form_data)

        # Check for unique email manually
        if Student.query.filter_by(email=form_data['email']).first():
            flash("Email already exists!", "danger")
            return render_template("student_form.html", title="Add New Student", form_data=form_data)

        new_student = Student(**form_data)
        db.session.add(new_student)
        db.session.commit()
        flash("Student added successfully!", "success")
        return redirect(url_for("index"))
            
    return render_template("student_form.html", title="Add New Student")

@app.route("/student/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    student = Student.query.get_or_404(student_id)
    if student.is_deleted:
        flash("Student not found", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        form_data = {
            "full_name": request.form.get("full_name"),
            "email": request.form.get("email"),
            "department": request.form.get("department"),
            "age": int(request.form.get("age") or 0),
        }
        
        try:
            StudentSchema(**form_data)
        except ValidationError as e:
            for error in e.errors():
                flash(f"{error['loc'][0]}: {error['msg']}", "danger")
            return render_template("student_form.html", student=student, title="Edit Student")

        # Check unique email (excluding current student)
        existing = Student.query.filter_by(email=form_data['email']).first()
        if existing and existing.id != student_id:
            flash("Email already belongs to another student!", "danger")
            return render_template("student_form.html", student=student, title="Edit Student")

        student.full_name = form_data['full_name']
        student.email = form_data['email']
        student.department = form_data['department']
        student.age = form_data['age']
        
        db.session.commit()
        flash("Student updated successfully!", "success")
        return redirect(url_for("index"))
        
    return render_template("student_form.html", student=student, title="Edit Student")

@app.route("/student/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    student.is_deleted = True  # Soft Delete
    db.session.commit()
    flash("Student record archived successfully!", "warning")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(port=5000, debug=True)
