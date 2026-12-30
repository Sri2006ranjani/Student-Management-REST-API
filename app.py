
from flask import Flask, jsonify, request, render_template
import sqlite3
from functools import wraps
from contextlib import closing

from config import Config
from logger import logger
from database import create_database

app = Flask(__name__)
app.config.from_object(Config)

# Automatically initialize the database when the app starts
create_database()


# Database connection
def get_connection():
    connection = sqlite3.connect(app.config["DATABASE"])
    connection.row_factory = sqlite3.Row
    return connection


# API authentication
def require_api_key(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != app.config["API_KEY"]:
            logger.warning("Unauthorized API access attempt")
            return jsonify({"error": "Unauthorized access"}), 401

        return function(*args, **kwargs)

    return wrapper


# Student validation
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
    logger.info("Home endpoint accessed")

    return jsonify({
        "message": "Student Management REST API is running!"
    }), 200


# Dashboard
@app.route("/dashboard", methods=["GET"])
def dashboard():
    logger.info("Student dashboard accessed")
    return render_template("index.html")


# CREATE - Add student
@app.route("/students", methods=["POST"])
@require_api_key
def add_student():

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    try:
        with closing(get_connection()) as connection:
            with connection:
                cursor = connection.cursor()

                cursor.execute(
                    """INSERT INTO students
                    (name, department, marks)
                    VALUES (?, ?, ?)""",
                    (
                        data["name"].strip(),
                        data["department"].strip(),
                        data["marks"]
                    )
                )

                student_id = cursor.lastrowid

        logger.info("Student added: ID %s", student_id)

        return jsonify({
            "message": "Student added successfully!",
            "student_id": student_id
        }), 201

    except sqlite3.Error:
        logger.exception("Database error while adding student")
        return jsonify({"error": "Database operation failed"}), 500


# READ - View all students
@app.route("/students", methods=["GET"])
@require_api_key
def get_students():

    try:
        with closing(get_connection()) as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM students")
            students = cursor.fetchall()

        logger.info("Student records retrieved")

        return jsonify([dict(student) for student in students]), 200

    except sqlite3.Error:
        logger.exception("Database error while retrieving students")
        return jsonify({"error": "Database operation failed"}), 500


# UPDATE - Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    try:
        with closing(get_connection()) as connection:
            with connection:
                cursor = connection.cursor()

                cursor.execute(
                    """UPDATE students
                    SET name=?, department=?, marks=?
                    WHERE id=?""",
                    (
                        data["name"].strip(),
                        data["department"].strip(),
                        data["marks"],
                        student_id
                    )
                )

                updated = cursor.rowcount

        if updated == 0:
            return jsonify({"error": "Student not found"}), 404

        logger.info("Student updated: ID %s", student_id)

        return jsonify({
            "message": "Student updated successfully!"
        }), 200

    except sqlite3.Error:
        logger.exception("Database error while updating students")
        return jsonify({"error": "Database operation failed"}), 500


# DELETE - Delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):

    try:
        with closing(get_connection()) as connection:
            with connection:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM students WHERE id=?",
                    (student_id,)
                )

                deleted = cursor.rowcount

        if deleted == 0:
            return jsonify({"error": "Student not found"}), 404

        logger.info("Student deleted: ID %s", student_id)

        return jsonify({
            "message": "Student deleted successfully!"
        }), 200

    except sqlite3.Error:
        logger.exception("Database error while deleting students")
        return jsonify({"error": "Database operation failed"}), 500


# Application error handler
@app.errorhandler(500)
def internal_server_error(error):
    logger.error("Internal server error: %s", error)

    return jsonify({
        "error": "Internal server error"
    }), 500


if __name__ == "__main__":
    logger.info("Student Management API starting")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=app.config["DEBUG"]
    )
