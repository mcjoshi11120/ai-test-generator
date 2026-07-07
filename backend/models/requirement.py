from pydantic import BaseModel, Field


class Requirement(BaseModel):
    id: str
    title: str
    description: str
    source: str = "manual"
    priority: str = "medium"


class RequirementInput(BaseModel):
    text: str = Field(..., min_length=1)
    title: str = "Untitled Requirement"
    source: str = "upload"
