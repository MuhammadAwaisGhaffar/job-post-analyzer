from pydantic import BaseModel, ValidationError
from typing import Literal

class JobPost(BaseModel):
    title: str
    skills: list[str]
    nice_to_have_skills: list[str] | None = None
    company: str | None = None
    location: str | None = None
    work_mode: Literal["on-site", "remote", "hybrid"] | None = None
    years_of_experience: int | None = None
    salary: str | None = None
    working_hours: str | None = None
if __name__ == "__main__":
    bad = {"title": "Software Engineer", "skills": ["Python", "JavaScript"],"work_mode": "onsite", "years_of_experience": "5", "salary": "not a number", "working_hours": "9am-5pm PKT"}
    good = {"title": "Software Engineer", "skills": ["Python", "JavaScript"], "company": "TechCorp", "location": "New York", "work_mode": "remote", "years_of_experience": 5, "salary": "120000 PKR per month", "working_hours": "9am-5pm PKT"}
    try:
        good_job = JobPost.model_validate(good)
        print(good_job) 
    except ValidationError as error:
        print(error) 
    try:
        JobPost.model_validate(bad)  
    except ValidationError as error:
        print(error)  