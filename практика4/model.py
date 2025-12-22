from pydantic import BaseModel, Field

class Todo(BaseModel): 
    id: int = Field(..., example=1)
    item: str = Field(..., example="Example schema")