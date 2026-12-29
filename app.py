
from flask import Flask, jsonify, request
import sqlite3
from functools import wraps

app = Flask(__name__)

# API authentication key
API_KEY = "student123"


# Connect to database
def get_connection():
    connection = sqlite3.connect("students.db")
    connection.row_factory = sqlite3.Row
    return connection


# Check API key
def require_api_key(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({"error": "Unauthorized access"}), 401

        return function(*args, **kwargs)

    return wrapper


# Validate student information
def validate_student(data):
    if not isinstance(data, dict):
        return "Please provide student details in JSON format"

    required_fields = ["name", "department", "marks"]

    for field in required_fields:
        if field not in data:
            return f"Missing field: {field}"

    if not isinstance(data["name"], str) or not data["name"].strip():
        return "Name must be a non-empty string"

    if not isinstance(data["department"], str) or not data["department"].strip():
        return "Department must be a non-empty string"

    if isinstance(data["marks"], bool):
        return "Marks must be a number between 0 and 100"

    if not isinstance(data["marks"], (int, float)):
        return "Marks must be a number between 0 and 100"

    if not 0 <= data["marks"] <= 100:
        return "Marks must be between 0 and 100"

    return None


# Home endpoint
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Student Management REST API is running!"
    })


# CREATE - Add student
@app.route("/students", methods=["POST"])
@require_api_key
def add_student():
    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
        (data["name"].strip(), data["department"].strip(), data["marks"])
    )

    connection.commit()
    student_id = cursor.lastrowid
    connection.close()

    return jsonify({
        "message": "Student added successfully!",
        "student_id": student_id
    }), 201


# READ - View all students
@app.route("/students", methods=["GET"])
@require_api_key
def get_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return jsonify([dict(student) for student in students]), 200


# UPDATE - Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):
    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE students SET name=?, department=?, marks=? WHERE id=?",
        (data["name"].strip(), data["department"].strip(),
         data["marks"], student_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully!"}), 200


# DELETE - Delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully!"}), 200


if __name__ == "__main__":
    app.run(debug=True)
