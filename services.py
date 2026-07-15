from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Course, Enrollment, Student


def create_enrollment_service(data, db: Session):

    student = db.query(Student).filter(Student.id == data.student_id).first()

    if student is None:
        raise HTTPException(404, "Student not found")

    course = db.query(Course).filter(Course.id == data.course_id).first()

    if course is None:
        raise HTTPException(404, "Course not found")

    if student.status != "ACTIVE":
        raise HTTPException(400, "Student is inactive")

    if course.status != "OPEN":
        raise HTTPException(400, "Course is closed")

    enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == data.student_id,
            Enrollment.course_id == data.course_id,
        )
        .first()
    )

    if enrollment:
        raise HTTPException(400, "Student already enrolled in this course")

    count = db.query(Enrollment).filter(Enrollment.course_id == data.course_id).count()

    if count >= course.max_students:
        raise HTTPException(400, "Course is full")

    enrollment = Enrollment(student_id=data.student_id, course_id=data.course_id)

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment


def get_student_courses_service(student_id: int, db: Session):

    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(404, "Student not found")

    courses = []

    for enrollment in student.enrollments:
        courses.append({"id": enrollment.course.id, "name": enrollment.course.name})

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses,
    }
