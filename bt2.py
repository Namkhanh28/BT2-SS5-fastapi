from fastapi import FastAPI, status
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]
class CreateEnroll(BaseModel):
    student_id: str
    course_id: int
@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: CreateEnroll):
    for enroll in enrollments:
        if enroll["student_id"] == enrollment.student_id and enroll["course_id"] == enrollment.course_id:
            return {
                "message": "Học viên đã đăng ký khóa học này trước đó."
            }
    new_enroll = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enroll)
    return {
        "message": "Enroll successfully",
        "data": new_enroll
    }