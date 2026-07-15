from pydantic import BaseModel
from typing import List
from datetime import datetime


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int
    status: str = "STUDYING"


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True


class CourseSimple(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseSimple]


class StudentDetail(BaseModel):
    id: int
    full_name: str
    email: str

    class Config:
        from_attributes = True


class CourseStudentsResponse(BaseModel):

    course_id: int
    course_name: str
    total_students: int
    students: List[StudentDetail]
