import json
from dataclasses import dataclass
from typing import Any




def dict_list_to_json(dict_list, filename):
    """преобразует список словарей в JSON строку и сохраняет в файл"""
    try:
        json_str = json.dumps(dict_list, ensure_ascii=False, indent=4)
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(json_str)
        return json_str
    except (TypeError, ValueError, IOError) as e:
        print(f"Ошибка при преобразовании списка словарей в JSON: {e}")
        return None
    
def json_to_dict_list(filename):
    """преобразует JSON строку из файла в список словарей"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            json_str = file.read()
            dict_list = json.loads(json_str)
        return dict_list
    except(TypeError, ValueError, IOError) as e:
        print(f"Ошибка при преобразовании в список словарей: {e}")
        return None

@dataclass
class JSONCRUD:

    def __init__(self, filename):
        self.filename = filename
    
    def read_students(self):
        return json_to_dict_list(self.filename)
    
    def add_student(self, student: dict) -> bool:
        student['date_of_birth'] = student['date_of_birth'].strftime('%Y-%m-%d')
        students = json_to_dict_list(self.filename)
        students.append(student)
        dict_list_to_json(students, self.filename)
        return True

    def update_student(self, student_id: int, updated_data: dict) -> dict | None:
        students = json_to_dict_list(self.filename)
        for student in students:
            if student.get("student_id") == student_id:
                student.update(updated_data)
                dict_list_to_json(students, self.filename)
                return student

    def delete_student(self, key: str, value: Any) -> bool:
        students = json_to_dict_list(self.filename)
        students = [student for student in students if student.get(key) != value] 
        dict_list_to_json(students, self.filename)
        return True
        


    





