from pydantic import BaseModel, Field


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


class Source(BaseModel):
    source: str
    distance: float
    text: str


class Answer(BaseModel):
    answer: str
    sources: list[Source]