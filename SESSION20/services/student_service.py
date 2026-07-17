from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import Student, Classroom

def success_response(status_code, message, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "data": data,
        "error": None,
        "path": path
    }

def error_response(status_code, message, error, path):
    raise HTTPException(
        status_code=status_code,
        detail={
            "statusCode": status_code,
            "message": message,
            "data": None,
            "error": error,
            "path": path
        }
    )

def get_students(db: Session):
    students = db.query(Student).all()

    return success_response(200,"Lấy danh sách sinh viên thành công",students,"/students")

def create_student(data, db: Session):

    classroom = (db.query(Classroom).filter(Classroom.id == data.class_id).first())

    if classroom is None:
        error_response(404,"Không tìm thấy lớp học","ERR-CLASS-01","/students")

    student = (db.query(Student).filter(Student.student_code == data.student_code).first())

    if student:
        error_response(400,"Mã sinh viên đã tồn tại!","ERR-STUDENT-01","/students")

    new_student = Student(
        student_code=data.student_code,
        full_name=data.full_name,
        email=data.email,
        class_id=data.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return success_response(201,"Thêm mới sinh viên thành công!",new_student,"/students")