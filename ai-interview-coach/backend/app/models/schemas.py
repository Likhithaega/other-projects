from pydantic import BaseModel

class InterviewRequest(BaseModel):
    role: str
    level: str


class AnswerRequest(BaseModel):
    session_id: str
    answer: str