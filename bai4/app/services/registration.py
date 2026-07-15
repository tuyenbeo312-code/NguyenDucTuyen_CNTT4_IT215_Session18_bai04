from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.student import Student
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.schemas.registration import EnrollmentCreate


def process_enrollment(db: Session, data: EnrollmentCreate):
    student = db.query(Student).filter(Student.id == data.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại.")
    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400, detail="Sinh viên phải ở trạng thái ACTIVE."
        )

    course = db.query(Course).filter(Course.id == data.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Khóa học không tồn tại.")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Khóa học đã CLOSED.")

    existing_enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == data.student_id,
            Enrollment.course_id == data.course_id,
        )
        .first()
    )
    if existing_enrollment:
        raise HTTPException(
            status_code=400, detail="Sinh viên đã đăng ký khóa học này."
        )

    current_enrollments_count = (
        db.query(Enrollment).filter(Enrollment.course_id == data.course_id).count()
    )
    if current_enrollments_count >= course.max_students:
        raise HTTPException(status_code=400, detail="Khóa học đã đủ số lượng tối đa.")

    new_enrollment = Enrollment(
        student_id=data.student_id, course_id=data.course_id, status=data.status
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment


def get_student_courses_list(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại.")

    enrolled_courses = [enrollment.course for enrollment in student.enrollments]

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": enrolled_courses,
    }


def get_students_by_course(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Khóa học không tồn tại.")

    students = (
        db.query(Student)
        .join(Enrollment, Student.id == Enrollment.student_id)
        .filter(
            Enrollment.course_id == course_id,
            Enrollment.status.in_(["STUDYING", "COMPLETED"]),
            Student.status == "ACTIVE",
        )
        .distinct()
        .order_by(Student.full_name.asc())
        .all()
    )

    return {
        "course_id": course.id,
        "course_name": course.name,
        "total_students": len(students),
        "students": students,
    }
