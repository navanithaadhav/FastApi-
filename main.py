from fastapi import FastAPI, Depends, HTTPException
from schemas import Todo as TodoSchema,TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal,Base,engine
from models import Todo 

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#POST -CREATE Todo item 
@app.post("/todos/", response_model=TodoSchema)
def create(todo: TodoCreate,db: Session = Depends(get_db)):
    # Logic to create a new todo item
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

# get - READ all todo items
@app.get("/todos/", response_model=list[TodoSchema])
def read_all(db: Session = Depends(get_db)):    
    todos = db.query(Todo).all()
    return todos    
# get - READ single todo item by id
@app.get("/todos/{todo_id}", response_model=TodoSchema)
def read_one(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


#put- UPDATE todo item by id
@app.put("/todos/{todo_id}", response_model=TodoSchema)
def update(todo_id: int, updated_todo: TodoCreate, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in updated_todo.dict().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo



#Delete - DELETE todo item by id
@app.delete("/todos/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"detail": "Todo deleted"}