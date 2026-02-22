from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from sqlalchemy.orm import Session

from database import get_db, init_db, SessionLocal
from models import Block, Classroom, Faculty, Course
from services.analytics import (
    calculate_classroom_utilization,
    calculate_faculty_workload,
    generate_insights,
)

app = FastAPI(title="Smart Campus Management System")

def seed_data(db):
    if db.query(Block).count() > 0:
        return

    # Blocks
    block_a = Block(name="Block A")
    block_b = Block(name="Block B")
    block_c = Block(name="Block C")
    db.add_all([block_a, block_b, block_c])
    db.commit()

    # Classrooms
    classroom_1 = Classroom(name="A101", capacity=60, block_id=block_a.id)
    classroom_2 = Classroom(name="A102", capacity=40, block_id=block_a.id)
    classroom_3 = Classroom(name="B201", capacity=80, block_id=block_b.id)
    classroom_4 = Classroom(name="B202", capacity=50, block_id=block_b.id)
    classroom_5 = Classroom(name="C301", capacity=100, block_id=block_c.id)
    classroom_6 = Classroom(name="C302", capacity=30, block_id=block_c.id)
    db.add_all([classroom_1, classroom_2, classroom_3, classroom_4, classroom_5, classroom_6])
    db.commit()

    # Faculty
    faculty_1 = Faculty(name="Dr. Sharma", department="CSE")
    faculty_2 = Faculty(name="Dr. Mehta", department="ECE")
    faculty_3 = Faculty(name="Dr. Verma", department="IT")
    faculty_4 = Faculty(name="Dr. Gupta", department="CSE")
    db.add_all([faculty_1, faculty_2, faculty_3, faculty_4])
    db.commit()

    # Courses
    course_1 = Course(name="AI", enrolled_students=55, faculty_id=faculty_1.id, classroom_id=classroom_1.id)
    course_2 = Course(name="ML", enrolled_students=35, faculty_id=faculty_1.id, classroom_id=classroom_2.id)
    course_3 = Course(name="Networks", enrolled_students=70, faculty_id=faculty_2.id, classroom_id=classroom_3.id)
    course_4 = Course(name="DBMS", enrolled_students=45, faculty_id=faculty_3.id, classroom_id=classroom_4.id)
    course_5 = Course(name="OS", enrolled_students=50, faculty_id=faculty_3.id, classroom_id=classroom_1.id)
    course_6 = Course(name="Data Structures", enrolled_students=90, faculty_id=faculty_4.id, classroom_id=classroom_5.id)
    course_7 = Course(name="Web Dev", enrolled_students=10, faculty_id=faculty_4.id, classroom_id=classroom_6.id)
    course_8 = Course(name="Cloud Computing", enrolled_students=38, faculty_id=faculty_1.id, classroom_id=classroom_2.id)
    course_9 = Course(name="Cyber Security", enrolled_students=25, faculty_id=faculty_1.id, classroom_id=classroom_4.id)
    course_10 = Course(name="IoT", enrolled_students=60, faculty_id=faculty_2.id, classroom_id=classroom_3.id)
    db.add_all([course_1, course_2, course_3, course_4, course_5, course_6, course_7, course_8, course_9, course_10])
    db.commit()

# Initialize database tables on startup
@app.on_event("startup")
def startup():
    init_db()
    db = SessionLocal()
    seed_data(db)
    print("Blocks:", db.query(Block).count())
    print("Classrooms:", db.query(Classroom).count())
    print("Faculty:", db.query(Faculty).count())
    print("Courses:", db.query(Course).count())
    db.close()

# Configure templates directory
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

# Mount static files directory
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")


@app.get("/", response_class=HTMLResponse)
def root(request: Request, db: Session = Depends(get_db)):
    """Render the main dashboard."""
    # Query all entities
    blocks = db.query(Block).all()
    classrooms = db.query(Classroom).all()
    faculty = db.query(Faculty).all()
    courses = db.query(Course).all()

    # Calculate analytics
    utilization_data = calculate_classroom_utilization(classrooms, courses)
    workload_data = calculate_faculty_workload(faculty, courses)
    insights = generate_insights(utilization_data, workload_data)

    context = {
        "request": request,
        "title": "Smart Campus Dashboard",
        "blocks": blocks,
        "classrooms": classrooms,
        "faculty": faculty,
        "utilization_data": utilization_data,
        "workload_data": workload_data,
        "insights": insights,
    }
    return templates.TemplateResponse("dashboard.html", context)


@app.post("/add-course")
def add_course(
    name: str = Form(...),
    enrolled_students: int = Form(...),
    faculty_id: int = Form(...),
    classroom_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """Add a new course."""
    course = Course(
        name=name,
        enrolled_students=enrolled_students,
        faculty_id=faculty_id,
        classroom_id=classroom_id
    )
    db.add(course)
    db.commit()
    return RedirectResponse(url="/", status_code=303)


@app.post("/delete-course/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    """Delete a course."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if course:
        db.delete(course)
        db.commit()
    return RedirectResponse(url="/", status_code=303)


