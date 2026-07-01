from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Course Management API")

# =====================
# DATA MẪU
# =====================
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

# =====================
# SCHEMA
# =====================
class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: int


# =====================
# CREATE
# =====================
@app.post("/courses")
def create_course(course: Course):
    new_id = max(c["id"] for c in courses) + 1 if courses else 1

    new_course = {
        "id": new_id,
        **course.dict()
    }

    courses.append(new_course)
    return new_course


# =====================
# READ ALL + FILTER + SEARCH
# =====================
@app.get("/courses")
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[int] = None,
    max_fee: Optional[int] = None
):
    result = courses

    # tìm theo keyword (name hoặc code)
    if keyword:
        result = [
            c for c in result
            if keyword.lower() in c["name"].lower()
            or keyword.lower() in c["code"].lower()
        ]

    # lọc min_fee
    if min_fee is not None:
        result = [c for c in result if c["fee"] >= min_fee]

    # lọc max_fee
    if max_fee is not None:
        result = [c for c in result if c["fee"] <= max_fee]

    return result


# =====================
# READ ONE
# =====================
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    raise HTTPException(status_code=404, detail="Course not found")


# =====================
# UPDATE
# =====================
@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    for index, c in enumerate(courses):
        if c["id"] == course_id:
            updated_course = {"id": course_id, **course.dict()}
            courses[index] = updated_course
            return updated_course

    raise HTTPException(status_code=404, detail="Course not found")


# =====================
# DELETE
# =====================
@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, c in enumerate(courses):
        if c["id"] == course_id:
            deleted = courses.pop(index)
            return {"message": "Deleted successfully", "course": deleted}

    raise HTTPException(status_code=404, detail="Course not found")