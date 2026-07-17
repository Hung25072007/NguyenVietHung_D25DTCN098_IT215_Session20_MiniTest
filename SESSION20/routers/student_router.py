from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.student_schemas import StudentCreate, ApiResponse
from services.student_service import get_students, create_student

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.get("/", response_model=ApiResponse)
def get_all_students(db: Session = Depends(get_db)):
    return get_students(db)

@router.post("/", response_model=ApiResponse)
def add_student(student: StudentCreate,db: Session = Depends(get_db)):
    return create_student(student, db)