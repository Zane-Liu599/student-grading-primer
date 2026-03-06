from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this


@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    try:
        students = db.get_all_students()
        return jsonify(students), 200
    except Exception:
        return jsonify({"error": "Could not fetch students"}), 404


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    student_data = request.json or {}

    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark") if "mark" in student_data else None
    if mark == "":
        mark = None

    if not name or not isinstance(name, str) or name.strip() == "":
        return jsonify({"error": "Invalid or missing 'name'"}), 404
    if not course or not isinstance(course, str) or course.strip() == "":
        return jsonify({"error": "Invalid or missing 'course'"}), 404

    if mark is not None:
        try:
            mark = int(mark)
        except Exception:
            return jsonify({"error": "'mark' must be an integer or null"}), 404
        # Validate reasonable range for marks
        if not (0 <= mark <= 100):
            return jsonify({"error": "mark must be between 0 and 100"}), 404

    try:
        created = db.insert_student(name.strip(), course.strip(), mark)
        return jsonify(created), 200
    except Exception:
        return jsonify({"error": "Failed to create student"}), 404


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    data = request.json or {}
    name = data.get("name") if "name" in data else None
    course = data.get("course") if "course" in data else None
    mark = data.get("mark") if "mark" in data else None
    if mark == "":
        mark = None

    if mark is not None:
        try:
            mark = int(mark)
        except Exception:
            return jsonify({"error": "'mark' must be an integer or null"}), 404
        # Validate reasonable range for marks on update
        if not (0 <= mark <= 100):
            return jsonify({"error": "mark must be between 0 and 100"}), 404

    try:
        updated = db.update_student(student_id, name=name, course=course, mark=mark)
        if not updated:
            return jsonify({"error": "Student not found"}), 404
        return jsonify(updated), 200
    except Exception:
        return jsonify({"error": "Failed to update student"}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    try:
        deleted = db.delete_student(student_id)
        if not deleted:
            return jsonify({"error": "Student not found"}), 404
        return jsonify(deleted), 200
    except Exception:
        return jsonify({"error": "Failed to delete student"}), 404


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    try:
        students = db.get_all_students()
        marks = [s["mark"] for s in students if isinstance(s.get("mark"), int)]
        count = len(marks)
        if count == 0:
            return jsonify({"count": 0, "average": 0, "min": None, "max": None}), 200
        average = round(sum(marks) / count, 2)
        return (
            jsonify({"count": count, "average": average, "min": min(marks), "max": max(marks)}),
            200,
        )
    except Exception:
        return jsonify({"error": "Failed to compute stats"}), 404


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
