from app.dao.base import BaseDAO
from app.database import async_session_maker
from app.students.models import Student
from sqlalchemy import select, insert, update, event, delete
from sqlalchemy.orm import joinedload
from app.majors.models import Major


@event.listens_for(Student, 'after_insert')
def recieve_after_insert(mapper, connection, target):
    major_id = target.major_id
    connection.execute(update(Major).where(Major.id == major_id).values(count_students = Major.count_students + 1))


@event.listens_for(Student, "before_delete")
def before_delete_handler(mapper, connection, target):
    # Сохраняем major_id в объекте перед удалением
    target._major_id_for_delete = target.major_id


@event.listens_for(Student, "after_delete")
def after_delete_handler(mapper, connection, target):
    # Используем сохранённое значение
    major_id = getattr(target, "_major_id_for_delete", None)
    if major_id:
        connection.execute(
            update(Major)
            .where(Major.id == major_id)
            .values(count_students=Major.count_students - 1)
        )


class StudentDAO(BaseDAO):
    model = Student

    @classmethod
    async def find_full_data(cls, student_id: int):
        async with async_session_maker() as session:

            query = select(cls.model).options(joinedload(cls.model.major)).filter_by(id=student_id)
            result = await session.execute(query)
            student_info = result.scalar_one_or_none()

            if not student_info:
                return None

            student_data = student_info.to_dict()
            student_data['major'] = student_info.major.major_name
            return student_data

    @classmethod
    async def find_students(cls, **student_data):
        async with async_session_maker() as session:
            query = select(cls.model).options(joinedload(cls.model.major)).filter_by(**student_data)
            result = await session.execute(query)
            students_info = result.scalars().all()
            students_data = []
            for student in students_info:
                student_dict = student.to_dict()
                student_dict['major'] = student.major.major_name if student.major else None
                students_data.append(student_dict)

            return students_data

    # @classmethod
    # async def add_student(cls, student_data: dict):
    #     async with async_session_maker() as session:
    #         async with session.begin():
    #             # Вставка нового студента
    #             stmt = (
    #                 insert(cls.model)
    #                 .values(**student_data)
    #                 .returning(cls.model.id, cls.model.major_id)
    #             )
    #             result = await session.execute(stmt)
    #             new_student_id, major_id = result.fetchone()

    #             update_major = (
    #                 update(Major)
    #                 .where(Major.id == major_id)
    #                 .values(count_students=Major.count_students + 1)
    #             )
    #             await session.execute(update_major)

    @classmethod
    async def add_student(cls, **student_data: dict):
        major_name = student_data.get("major").value
        del student_data['major']
        async with async_session_maker() as session:
            async with session.begin():
                if major_name:
                    print(major_name)
                    result = await session.execute(
                        select(Major).where(Major.major_name == major_name)
                    )
                    major = result.scalar_one_or_none()
                    print(f"major: {major}")

                    if not major:
                        raise ValueError(f"Специальность '{major_name}' не найдена")

                    # Добавляем major_id вместо major
                    student_data['major_id'] = major.id
                new_student = Student(**student_data)
                session.add(new_student)
                await session.flush()
                new_student_id = new_student.id
                return new_student_id


    @classmethod
    async def delete_student_by_id(cls, student_id: int):
        async with async_session_maker() as session:
            async with session.begin():
                # Сначала получаем студента с major_id
                query = select(cls.model).filter_by(id=student_id)
                result = await session.execute(query)
                student_to_delete = result.scalar_one_or_none()

                if not student_to_delete:
                    return None

                # Сохраняем major_id до удаления
                major_id = student_to_delete.major_id

                # Удаляем студента
                await session.delete(student_to_delete)

                # Вручную обновляем счётчик
                # await session.execute(
                #     update(Major)
                #     .where(Major.id == major_id)
                #     .values(count_students=Major.count_students - 1)
                # )

                return student_id
