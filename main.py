from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentCoursesResponse,
)
from services import (
    create_enrollment_service,
    get_student_courses_service,
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(data: EnrollmentCreate, db: Session = Depends(get_db)):
    return create_enrollment_service(data, db)


@app.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    return get_student_courses_service(student_id, db)
