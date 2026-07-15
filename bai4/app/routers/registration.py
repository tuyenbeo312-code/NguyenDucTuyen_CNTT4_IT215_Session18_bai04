from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from app.schemas import registration as schemas
from app.services import registration as services

router = APIRouter(tags=["Course Management API"])


@router.post(
    "/enrollments",
    response_model=schemas.EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(data: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return services.process_enrollment(db, data)


@router.get(
    "/students/{student_id}/courses", response_model=schemas.StudentCoursesResponse
)
def read_student_courses(student_id: int, db: Session = Depends(get_db)):
    return services.get_student_courses_list(db, student_id)


@router.get(
    "/courses/{course_id}/students", response_model=schemas.CourseStudentsResponse
)
def read_students_in_course(course_id: int, db: Session = Depends(get_db)):
    return services.get_students_by_course(db, course_id)
