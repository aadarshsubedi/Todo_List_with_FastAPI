from passlib.context import CryptContext
from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from database import SessionLocal
from models import UserModel
from datetime import datetime,timedelta


oauth2_scheme=OAuth2PasswordBearer(tokenUrl="users/login")

def get_db():
    db=SessionLocal()
    try:
        yield(db)
    finally:
        db.close()
        

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    credential_exception=HTTPException(
        status_code=401,
        detail="Couldnot Validate Credential",
        headers={"WWW-Authenticate":"Bearer"},
    )
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username:str=payload.get("sub")
        if username is None:
            raise credential_exception
    except JWTError:
        raise credential_exception
    user=db.query(UserModel).filter(UserModel.username==username).first()
    if user is None:
        raise credential_exception
    return user

#This set up bcrypt as our hashing alogrithm 
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash_password(password:str)->str:
    return pwd_context.hash(password)

def verify_password(plain_password:str, hashed_password:str)-> bool:
    return pwd_context.verify(plain_password,hashed_password)



SECRET_KEY="DSDGKFUGUKDGNRKFRNFFFEEWFE5566F5E5R5353362362"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt