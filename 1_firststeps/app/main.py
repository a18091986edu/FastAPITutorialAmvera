from fastapi import FastAPI, status
from utils import json_to_dict_list
import os
from typing import Optional

path_to_json = os.path.join(os.path.dirname(os.path.dirname(__file__)), "students.json")
print(f"JSON: {path_to_json}")

app = FastAPI()

 
@app.get("/students", status_code=status.HTTP_301_MOVED_PERMANENTLY)
async def get_all_students() -> list[dict]:
    return json_to_dict_list(path_to_json)


@app.get("/students_by_course_and_name")
async def get_students_by_course_and_name(course: Optional[int] = None, name: Optional[str] = None) -> list[dict]:
    try:
        if course is None and name is None:
            return json_to_dict_list(path_to_json)
        if course and name:
            return [student for student in json_to_dict_list(path_to_json) if student["course"] == course and student["first_name"] == name]
        if course:
            return [student for student in json_to_dict_list(path_to_json) if student["course"] == course]
        if name:
            print(name)
            return [student for student in json_to_dict_list(path_to_json) if student["first_name"] == name]
    except Exception as e:
        return e
    
@app.get("/students/{course}")
async def get_students_by_course_major_and_enrollment_year(
    course: int,
    major: str | None = None,
    enrollment_year: int | None = 2018
) -> list[dict] | None:
    students = json_to_dict_list(path_to_json)
    filtered_students = [student for student in students if student.get("course") == course]
    if major:
        filtered_students = [student for student in filtered_students if student.get("major") == major]
    if filtered_students:
        filtered_students = [student for student in filtered_students if student.get("enrollment_year") == enrollment_year]
    return filtered_students

    

    


