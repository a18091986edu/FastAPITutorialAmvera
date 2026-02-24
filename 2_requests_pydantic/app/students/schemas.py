from pydantic import BaseModel, Field, field_validator, ValidationError, EmailStr
from typing import Any
from enum import Enum
from datetime import date, datetime
import re


class Major(str, Enum):
    informatics = "Информатика"
    economics = "Экономика"
    law = "Право"
    medicine = "Медицина"
    engineering = "Инженерия"
    languages = "Языки"
    bio = "Биология" 
    math = "Математика"
    eco = "Экология"


class SStudent(BaseModel):
    student_id: int
    phone_number: str = Field(default =..., description = "Номер телефона студента")
    first_name: str = Field(default =..., description = "Имя студента")
    last_name: str = Field(default=..., min_length=1, max_length=50, description="Фамилия студента")
    date_of_birth: date = Field(default=..., description="Дата рождения студента в формате ГГГГ-ММ-ДД")
    email: EmailStr = Field(default=..., description="Электронная почта студента")
    address: str = Field(default=..., min_length=10, max_length=200, description="Адрес студента")
    enrollment_year: int = Field(default=..., ge=2002, description="Год поступления студента")
    major: Major = Field(default=..., description="Специальность студента")
    course: int = Field(default=..., ge=1, le=6, description="Курс студента")
    special_notes: str | None = Field(default=None, max_length=500, description="Специальные заметки")

    @field_validator("phone_number")
    @classmethod
    def validate_phone_number(cls, value: str) -> str:
        if not re.match(r"^\+7\d{10}$", value):
            raise ValueError("Неправильный формат номера телефона. Должен начинаться с +7 и содержать от 5 до 15 цифр.")
        return value

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value: date) -> date:
        if value and value >= date.today():
            raise ValueError("Дата рождения не может быть в будущем.")
        return value


class SStudentUpdate(BaseModel):
    student_id: int
    major: Major = Field(default=..., description="Специальность студента")
    course: int = Field(default=..., ge=1, le=6, description="Курс студента")

class SSTudentDelete(BaseModel):
    key: str
    value: Any


class RBStudent:
    def __init__(self, course: int, major: str | None = None, enrollment_year: int | None = 2018):
        self.course = course
        self.major = major
        self.enrollment_year = enrollment_year
