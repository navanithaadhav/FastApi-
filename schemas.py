from pydantic import BaseModel

# base schema for todo items
class TodoBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False
    
    
# for creating new todos   
class TodoCreate(TodoBase):
    pass

# for responses
class Todo(TodoBase):
    id: int
    class Config:
        orm_mode = True 

    