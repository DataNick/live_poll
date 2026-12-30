from pydantic import BaseModel, ConfigDict, Field
from typing import Annotated

# reusable type that means a string with at least 1 character
OptionText = Annotated[str, Field(min_length=1)]

# requests
class PollCreate(BaseModel):
  title: str = Field(min_length=1)
  description: str | None = None
  options: list[OptionText] = Field(min_length=2)

class VoteCreate(BaseModel):
  option_id: int
  voter_id: str

# responses
class OptionRead(BaseModel):
  model_config = ConfigDict(from_attributes=True)
  id: int
  text: str

class OptionResult(BaseModel):
  id: int
  text: str
  votes: int

class PollRead(BaseModel):
  model_config = ConfigDict(from_attributes=True)
  id: int
  title: str
  description: str | None
  options: list[OptionRead]

