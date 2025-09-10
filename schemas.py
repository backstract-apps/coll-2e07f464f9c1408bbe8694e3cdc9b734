from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    student_name: Optional[str]=None


class ReadStudents(BaseModel):
    student_name: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: Optional[str]=None


class ReadCourses(BaseModel):
    course_name: Optional[str]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    teacher_name: Optional[str]=None


class ReadTeachers(BaseModel):
    teacher_name: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class CourseTeachers(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None


class ReadCourseTeachers(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    class Config:
        from_attributes = True


class User(BaseModel):
    name: Optional[str]=None


class ReadUser(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    student_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    course_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    teacher_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersTeacherId(BaseModel):
    teacher_id: Optional[int]=None
    teacher_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCourseTeachers(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCourseTeachersCourseTeacherId(BaseModel):
    course_teacher_id: Optional[int]=None
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    student_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserCreate(BaseModel):
    name: Optional[str]=None

    @field_validator('name')
    def validate_name(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'name' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z]+(?:[ -'][a-zA-Z]+)*$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'name' does not match regex pattern")
        return value

    class Config:
        from_attributes = True

