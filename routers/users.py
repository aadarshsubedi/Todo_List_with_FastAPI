from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from database import SessionLocal   
from models import UserModel
from schemas import UserCreate, UserOut, UserLogin
from auth import hash_password,create_access_token,verify_password
from fastapi.security import OAuth2PasswordRequestForm

router=APIRouter(
    prefix="/users",
    tags=["users"]
)

def get_db():
    db=SessionLocal()
    try:
        yield(db)
    finally:
        db.close()

@router.post("/register",response_model=UserOut)
def register(user:UserCreate,db:Session=Depends(get_db)):
    existing_user=db.query(UserModel).filter(UserModel.username==user.username).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Username already taken")
    
    new_user=UserModel(
        username=user.username,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    db_user=db.query(UserModel).filter(UserModel.username==form_data.username).first()
    if not db_user or not verify_password(form_data.password, db_user.hashed_password):
        raise HTTPException(status_code=401,detail="Invalid Username or Password")
    access_token=create_access_token(data={"sub":db_user.username})
    return {"access_token": access_token, "token_type":"bearer"}
