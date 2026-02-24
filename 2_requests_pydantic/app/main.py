from fastapi import FastAPI, Depends
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import Request
from app.students.schemas import SStudent, RBStudent, SStudentUpdate, SSTudentDelete
from utils import json_to_dict_list, JSONCRUD
import os
path_to_json = os.path.join(os.path.dirname(os.path.dirname(__file__)), "students.json")
print(f"JSON: {path_to_json}")


JSONCRUD(path_to_json).read_students()

app = FastAPI()


# @app.exception_handler(RequestValidationError)
# async def validation_exception_handler(request: Request, exc: RequestValidationError):
#     # Выводим подробную информацию об ошибке в консоль
#     print("\n" + "=" * 50)
#     print("ОШИБКА ВАЛИДАЦИИ:")
#     print(f"URL: {request.url}")
#     print(f"Метод: {request.method}")
#     print(f"Тело запроса: {await request.body()}")
#     print("\nДетали ошибки:")
#     for error in exc.errors():
#         print(f"  - Поле: {error.get('loc', [])}")
#         print(f"    Ошибка: {error.get('msg', '')}")
#         print(f"    Тип: {error.get('type', '')}")
#     print("=" * 50 + "\n")

#     # Возвращаем стандартный ответ FastAPI
#     return JSONResponse(
#         status_code=422,
#         content={"detail": exc.errors()},
#     )


@app.get("/student")
async def get_student(student_id: int) -> SStudent | None:
    students = json_to_dict_list(path_to_json)
    for student in students:
        if student.get("student_id") == student_id:
            return student

@app.get("/students_by_course_and_name")
async def get_students_by_course_and_name(course: int | None = None, name: str | None = None
) -> list[SStudent]:
    try:
        if course is None and name is None:
            return json_to_dict_list(path_to_json)
        if course and name:
            return [
                student
                for student in json_to_dict_list(path_to_json)
                if student["course"] == course and student["first_name"] == name
            ]
        if course:
            return [
                student
                for student in json_to_dict_list(path_to_json)
                if student["course"] == course
            ]
        if name:
            print(name)
            return [
                student
                for student in json_to_dict_list(path_to_json)
                if student["first_name"] == name
            ]
    except Exception as e:
        return e


@app.get("/students/{course}")
async def get_students_by_course_major_and_enrollment_year(
    course: int, major: str | None = None, enrollment_year: int | None = 2018
) -> list[SStudent] | None:
    students = json_to_dict_list(path_to_json)
    filtered_students = [
        student for student in students if student.get("course") == course
    ]
    if major:
        filtered_students = [
            student for student in filtered_students if student.get("major") == major
        ]
    if filtered_students:
        filtered_students = [
            student
            for student in filtered_students
            if student.get("enrollment_year") == enrollment_year
        ]
    return filtered_students


@app.get("/students/depends/{course}")
async def get_students_by_course_major_and_enrollment_year(
    data: RBStudent = Depends()
) -> list[SStudent] | None:
    students = json_to_dict_list(path_to_json)
    filtered_students = [
        student for student in students if student.get("course") == data.course
    ]
    if data.major:
        filtered_students = [
            student for student in filtered_students if student.get("major") == data.major
        ]
    if filtered_students:
        filtered_students = [
            student
            for student in filtered_students
            if student.get("enrollment_year") == data.enrollment_year
        ]
    return filtered_students


@app.post("/add_student")
async def add_student(student: SStudent) -> bool:
    print(student)
    try:
        return JSONCRUD(path_to_json).add_student(student.model_dump())
    except Exception as e:
        print(e)

@app.patch("/update_student/{student_id}")
async def update_student(SStudentUpdate: SStudentUpdate = Depends()) -> SStudent | None:
    try:
        return JSONCRUD(path_to_json).update_student(SStudentUpdate.student_id, SStudentUpdate.model_dump())
    except Exception as e:
        print(e)

@app.delete("/delete_student/")
async def delete_student(data: SSTudentDelete) -> bool:
    try:
        return JSONCRUD(path_to_json).delete_student(data.key, data.value)
    except Exception as e:
        print(e)