from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    name: str = Field(..., min_length=1)
    instructor: str = Field(..., min_length=1)
    status: str
    hours: int = Field(..., gt=0)


class CourseUpdate(BaseModel):
    name: str = Field(..., min_length=1)
    instructor: str = Field(..., min_length=1)
    status: str
    hours: int = Field(..., gt=0)