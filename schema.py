
from pydantic import BaseModel


# Job Post Schema 
# None means the value can be missing
class Extracted(BaseModel):
    job_title: str | None = None
    experience: str | None = None
    skills: list[str] = []
    work_type: str | None = None
    salary: str | None = None
