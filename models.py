from sqlalchemy import Column, Integer, String, Boolean,ForeignKey
from database import Base

class TodoModel(Base):
    __tablename__="todos"
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    done=Column(Boolean,default=False)
    owner_id=Column(Integer,ForeignKey("users.id"))
    
class UserModel(Base):
    __tablename__="users"
    id= Column(Integer,primary_key=True,index=True)
    username=Column(String,unique=True,index=True)
    hashed_password=Column(String)
    
    