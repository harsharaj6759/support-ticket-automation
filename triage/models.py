from pydantic import BaseModel, ConfigDict, Field


class Ticket(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int = Field(gt=0, strict=True)
    title: str = Field(min_length=1)
    description: str = Field(default="")
