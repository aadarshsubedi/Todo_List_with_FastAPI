from fastapi import APIRouter,HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import TodoModel,UserModel
from schemas import TodoCreate,Todo
from auth import get_current_user


router=APIRouter(
    prefix="/todos",
    tags=["todos"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/",response_model=Todo)
def create_todo(todo:TodoCreate, db:Session=Depends(get_db),current_user:UserModel=Depends(get_current_user)):
    db_todo=TodoModel(title=todo.title,done=todo.done,owner_id=current_user.id)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


@router.get("/",response_model=list[Todo])
def get_todos(db:Session=Depends(get_db),current_user:UserModel=Depends(get_current_user)):
    return db.query(TodoModel).filter(TodoModel.owner_id==current_user.id).all()

@router.get("/{todo_id}",response_model=Todo)
def get_todo(todo_id:int, db:Session=Depends(get_db),current_user:UserModel=Depends(get_current_user)):
    todo=db.query(TodoModel).filter(TodoModel.id == todo_id,TodoModel.owner_id==current_user.id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    return todo

@router.put("/{todo_id}",response_model=Todo)
def update_todo(todo_id:int,update_todo:TodoCreate, db:Session=Depends(get_db),current_user:UserModel=Depends(get_current_user)):
    todo=db.query(TodoModel).filter(TodoModel.id == todo_id,TodoModel.owner_id==current_user.id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    todo.title=update_todo.title
    todo.done=update_todo.done
    db.commit()
    db.refresh(todo)
    return todo

@router.delete("/{todo_id}")
def delete_todo(todo_id:int, db:Session=Depends(get_db),current_user:UserModel=Depends(get_current_user)):
    todo=db.query(TodoModel).filter(TodoModel.id== todo_id,TodoModel.owner_id==current_user.id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo Not Found")
    db.delete(todo)
    db.commit()
    return {"message": f"Todo: {todo_id} deleted"}
