from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL="sqlite:///./todos.db"
# The engine is what connect python with the database file
engine= create_engine(DATABASE_URL, connect_args={"check_same_thread":False})

# Session is like a "Conversation" we open with the database to do the stuff(add,read,update,delete)
SessionLocal=sessionmaker(autocommit=False, autoflush=False,bind=engine)

#Base is a special class that all our database model will inherit from   
Base=declarative_base()