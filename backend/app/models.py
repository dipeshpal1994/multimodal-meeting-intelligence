from pydantic import BaseModel, Field


class MeetingInput(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    transcript: str = Field(min_length=1, max_length=500_000)


class SearchInput(BaseModel):
    query: str = Field(min_length=2, max_length=1_000)
