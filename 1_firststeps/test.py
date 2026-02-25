import requests
import time


def get_all_students() -> list[dict] | None:
    url = "http://127.0.0.1:8000/students"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()

def get_students_by_course_and_name(course: int, name: str) -> list[dict] | None:
    url = "http://127.0.0.1:8000/students_by_course_and_name"
    params = {"course": course, "name": name}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()

for course in range(1, 7):
    print(get_students_by_course_and_name(course, "Иван"))

# while(True):
#     students = get_all_students()
#     if students:
#         for s in students:
#             print(s.get("first_name"))
#     else:
#         print(None)

#     time.sleep(3)


