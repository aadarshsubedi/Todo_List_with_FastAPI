from fastapi import FastAPI,HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models import TodoModel

#This line create a actual todo.db file and the todo table inside it 
Base.metadata.create_all(bind=engine)

app=FastAPI()

# This is the API's data shape (Pydantic)- used for the validation request/responses
class Todo(BaseModel):
    id:int
    title:str
    done:bool=False

# A helper function to get the a database session for each request and close if afterwards
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/todos")
def create_todo(todo:Todo, db:Session=Depends(get_db)):
    db_todo=TodoModel(id=todo.id,title=todo.title,done=todo.done)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


@app.get("/todos")
def get_todo(db:Session=Depends(get_db)):
    return db.query(TodoModel).all()

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db:Session=Depends(get_db)):
    todo=db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    return todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,update_todo:Todo, db:Session=Depends(get_db)):
    todo=db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    todo.title=update_todo.title
    todo.done=update_todo.done
    db.commit()
    db.refresh(todo)
    return todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int, db:Session=Depends(get_db)):
    todo=db.query(TodoModel).filter(TodoModel.id== todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    db.delete(todo)
    db.commit()
    return {"message": f"Todo: {todo_id} deleted"}








# app=FastAPI()

# todos=[]
# @app.post("/todos")
# def create_todos(todo:Todo):
#     todos.append(todo)
#     return todo

# @app.get("/list_todos")
# def view_todo():
#     return todos

# @app.put("/todos/{todo_id}")
# def update_todo(todo_id:int, updated_todo:Todo):
#     for index, todo in enumerate(todos):
#         if todo.id==todo_id:
#             todos[index]=updated_todo
#             return updated_todo 
#     raise HTTPException(status_code=404,detail="Todo Not Found")
            

# @app.delete("/todos/{todo_id}")
# def delete_todo(todo_id:int):
#     for index, todo in enumerate(todos):
#         if todo.id==todo_id:
#             todos.pop(index)
#             return {"message":f"Todo {todo_id} Deleted"}
#     raise HTTPException(status_code=404,detail="Todo Not Found")
