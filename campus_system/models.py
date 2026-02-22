from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Block(Base):
    __tablename__ = "blocks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)

    classrooms = relationship("Classroom", back_populates="block")


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    capacity = Column(Integer)
    block_id = Column(Integer, ForeignKey("blocks.id"))

    block = relationship("Block", back_populates="classrooms")
    courses = relationship("Course", back_populates="classroom")


class Faculty(Base):
    __tablename__ = "faculty"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    department = Column(String)

    courses = relationship("Course", back_populates="faculty")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    enrolled_students = Column(Integer)
    faculty_id = Column(Integer, ForeignKey("faculty.id"))
    classroom_id = Column(Integer, ForeignKey("classrooms.id"))

    faculty = relationship("Faculty", back_populates="courses")
    classroom = relationship("Classroom", back_populates="courses")
