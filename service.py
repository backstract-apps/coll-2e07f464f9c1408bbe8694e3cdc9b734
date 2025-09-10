from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    student_name: str = raw_data.student_name

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "student_id": student_id,
            "student_name": student_name,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def get_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_name: str = raw_data.course_name

    record_to_be_added = {"course_name": course_name}
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_course_id(db: Session, raw_data: schemas.PutCoursesCourseId):
    course_id: int = raw_data.course_id
    course_name: str = raw_data.course_name

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {"course_id": course_id, "course_name": course_name}.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_teachers(db: Session):

    query = db.query(models.Teachers)

    teachers_all = query.all()
    teachers_all = (
        [new_data.to_dict() for new_data in teachers_all]
        if teachers_all
        else teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_all": teachers_all},
    }
    return res


async def get_teachers_teacher_id(db: Session, teacher_id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))

    teachers_one = query.first()

    teachers_one = (
        (
            teachers_one.to_dict()
            if hasattr(teachers_one, "to_dict")
            else vars(teachers_one)
        )
        if teachers_one
        else teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_one": teachers_one},
    }
    return res


async def post_teachers(db: Session, raw_data: schemas.PostTeachers):
    teacher_name: str = raw_data.teacher_name

    record_to_be_added = {"teacher_name": teacher_name}
    new_teachers = models.Teachers(**record_to_be_added)
    db.add(new_teachers)
    db.commit()
    db.refresh(new_teachers)
    teachers_inserted_record = new_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_inserted_record": teachers_inserted_record},
    }
    return res


async def put_teachers_teacher_id(db: Session, raw_data: schemas.PutTeachersTeacherId):
    teacher_id: int = raw_data.teacher_id
    teacher_name: str = raw_data.teacher_name

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))
    teachers_edited_record = query.first()

    if teachers_edited_record:
        for key, value in {
            "teacher_id": teacher_id,
            "teacher_name": teacher_name,
        }.items():
            setattr(teachers_edited_record, key, value)

        db.commit()
        db.refresh(teachers_edited_record)

        teachers_edited_record = (
            teachers_edited_record.to_dict()
            if hasattr(teachers_edited_record, "to_dict")
            else vars(teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_edited_record": teachers_edited_record},
    }
    return res


async def delete_teachers_teacher_id(db: Session, teacher_id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teachers_deleted = record_to_delete.to_dict()
    else:
        teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_deleted": teachers_deleted},
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def get_enrollments_enrollment_id(db: Session, enrollment_id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date

    record_to_be_added = {
        "course_id": course_id,
        "student_id": student_id,
        "enrollment_date": enrollment_date,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def put_enrollments_enrollment_id(
    db: Session, raw_data: schemas.PutEnrollmentsEnrollmentId
):
    enrollment_id: int = raw_data.enrollment_id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "course_id": course_id,
            "student_id": student_id,
            "enrollment_id": enrollment_id,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def delete_enrollments_enrollment_id(db: Session, enrollment_id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_course_teachers(db: Session):

    query = db.query(models.CourseTeachers)

    course_teachers_all = query.all()
    course_teachers_all = (
        [new_data.to_dict() for new_data in course_teachers_all]
        if course_teachers_all
        else course_teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_teachers_all": course_teachers_all},
    }
    return res


async def get_course_teachers_course_teacher_id(db: Session, course_teacher_id: int):

    query = db.query(models.CourseTeachers)
    query = query.filter(
        and_(models.CourseTeachers.course_teacher_id == course_teacher_id)
    )

    course_teachers_one = query.first()

    course_teachers_one = (
        (
            course_teachers_one.to_dict()
            if hasattr(course_teachers_one, "to_dict")
            else vars(course_teachers_one)
        )
        if course_teachers_one
        else course_teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_teachers_one": course_teachers_one},
    }
    return res


async def post_course_teachers(db: Session, raw_data: schemas.PostCourseTeachers):
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id

    record_to_be_added = {"course_id": course_id, "teacher_id": teacher_id}
    new_course_teachers = models.CourseTeachers(**record_to_be_added)
    db.add(new_course_teachers)
    db.commit()
    db.refresh(new_course_teachers)
    course_teachers_inserted_record = new_course_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_teachers_inserted_record": course_teachers_inserted_record},
    }
    return res


async def put_course_teachers_course_teacher_id(
    db: Session, raw_data: schemas.PutCourseTeachersCourseTeacherId
):
    course_teacher_id: int = raw_data.course_teacher_id
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id

    query = db.query(models.CourseTeachers)
    query = query.filter(
        and_(models.CourseTeachers.course_teacher_id == course_teacher_id)
    )
    course_teachers_edited_record = query.first()

    if course_teachers_edited_record:
        for key, value in {
            "course_id": course_id,
            "teacher_id": teacher_id,
            "course_teacher_id": course_teacher_id,
        }.items():
            setattr(course_teachers_edited_record, key, value)

        db.commit()
        db.refresh(course_teachers_edited_record)

        course_teachers_edited_record = (
            course_teachers_edited_record.to_dict()
            if hasattr(course_teachers_edited_record, "to_dict")
            else vars(course_teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_teachers_edited_record": course_teachers_edited_record},
    }
    return res


async def delete_course_teachers_course_teacher_id(db: Session, course_teacher_id: int):

    query = db.query(models.CourseTeachers)
    query = query.filter(
        and_(models.CourseTeachers.course_teacher_id == course_teacher_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        course_teachers_deleted = record_to_delete.to_dict()
    else:
        course_teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_teachers_deleted": course_teachers_deleted},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    student_name: str = raw_data.student_name

    record_to_be_added = {"student_name": student_name}
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def post_user_create(db: Session, raw_data: schemas.PostUserCreate):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    add_a_record = new_user.to_dict()

    res = {
        "status": 201,
        "message": "user created successfull.",
        "data": {"insert_a_records": add_a_record},
    }
    return res
