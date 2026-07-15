from datetime import datetime

from pydantic import BaseModel


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    model_config = {"from_attributes": True}


class CourseItem(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: list[CourseItem]
