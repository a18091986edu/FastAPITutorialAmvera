from pydantic import ValidationError
from schemas import SStudent
from datetime import date


def test_valid_student_data(data: dict) -> None:
    try:
        student = SStudent(**data)
        print(student)
    except ValidationError as e:
        print(f"Ошибка валидации данных студента: {e}")


student_data = {
    "student_id": 1,
    "phone_number": "+71234567890",
    "first_name": "Иван",
    "last_name": "Иванов",
    "date_of_birth": date(2000, 1, 1),
    "email": "ivan.ivanov@example.com",
    "address": "Москва, ул. Пушкина, д. Колотушкина",
    "enrollment_year": 2015,
    "major": "Информатика",
    "course": 3,
    # "special_notes": "Увлекается программированием",
}

test_valid_student_data(student_data)