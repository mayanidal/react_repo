from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import CourseCreate, CourseUpdate


app = FastAPI(
    title="Course Management API",
    description="Backend API for my React Course Dashboard",
    version="1.0.0"
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Temporary application data
courses = [
    {
        "id": 1,
        "name": "Artificial Intelligence",
        "instructor": "Dr. Ahmad",
        "status": "Active",
        "hours": 3
    },
    {
        "id": 2,
        "name": "Machine Learning",
        "instructor": "Dr. Sara",
        "status": "Active",
        "hours": 3
    },
    {
        "id": 3,
        "name": "Web Development",
        "instructor": "Dr. Omar",
        "status": "Completed",
        "hours": 3
    },
    {
        "id": 4,
        "name": "Database Systems",
        "instructor": "Dr. Lina",
        "status": "Active",
        "hours": 3
    }
]


@app.get("/")
def home():
    return {
        "message": "Welcome to my Course Management API"
    }


@app.get("/courses")
def get_courses(status: str | None = None):

    if status is None:
        return courses

    return [
        course
        for course in courses
        if course["status"].lower() == status.lower()
    ]


@app.get("/courses/{course_id}")
def get_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.post("/courses", status_code=201)
def create_course(course: CourseCreate):

    new_id = max(
        [course_item["id"] for course_item in courses],
        default=0
    ) + 1

    new_course = {
        "id": new_id,
        "name": course.name,
        "instructor": course.instructor,
        "status": course.status,
        "hours": course.hours
    }

    courses.append(new_course)

    return {
        "message": "Course created successfully",
        "course": new_course
    }


@app.put("/courses/{course_id}")
def update_course(course_id: int, course: CourseUpdate):

    for existing_course in courses:

        if existing_course["id"] == course_id:

            existing_course["name"] = course.name
            existing_course["instructor"] = course.instructor
            existing_course["status"] = course.status
            existing_course["hours"] = course.hours

            return {
                "message": "Course updated successfully",
                "course": existing_course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for index, course in enumerate(courses):

        if course["id"] == course_id:

            deleted_course = courses.pop(index)

            return {
                "message": "Course deleted successfully",
                "course": deleted_course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )