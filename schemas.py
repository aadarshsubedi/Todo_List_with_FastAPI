from pydantic import BaseModel, Field,field_validator

class TodoCreate(BaseModel):
    title:str=Field(min_length=1,max_length=100)
    done:bool=False
    
    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls,value):
        if value.strip()=="":
            raise ValueError("Title field cannot be blank ")
        return value

class Todo(BaseModel):
    id:int
    title:str
    done:bool=False
class UserCreate(BaseModel):
    username: str=Field(min_length=3,max_length=50)
    password:str=Field(min_length=6)
    
class UserOut(BaseModel):
    id:int
    username:str
    
    class config:
        from_attributes=True
        
class UserLogin(BaseModel):
    username:str
    password:str