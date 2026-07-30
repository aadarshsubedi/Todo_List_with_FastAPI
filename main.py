from fastapi import FastAPI
from database import engine,Base
from routers import todos,users

#This line create a actual todo.db file and the todo table inside it 
Base.metadata.create_all(bind=engine)
app=FastAPI()

app.include_router(todos.router)
app.include_router(users.router)