from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import Session,sessionmaker, declarative_base
from fastapi import FastAPI,Depends,HTTPException

app = FastAPI()

DATABASE_URL = "sqlite:///./test_alchemy.db"

# database creation using engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

# Operations handle using sessionmaker
sessionLocal = sessionmaker(bind=engine)

# Providing base to create model
Base = declarative_base()

# Creating model time
class Todo(Base):
    __tablename__ = "todos"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(String)
    
Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# @app.get("/")
# def home(db: Session=Depends(get_db)):
#     return {
#         "message":"DB connected Successfully"
#     }

# create API 
@app.post("/todos")
def create_todo(title:str, db:Session=Depends(get_db)):
    todo = Todo(title=title, completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"Todo created",
        "data":todo
    }
    
# Read all data
@app.get("/todos")
def get_todos(db:Session=Depends(get_db)):
    todos = db.query(Todo).all()
    return {
        "total":len(todos),
        "data": todos,
    }
    
# Read data based on ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db:Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )
    return todo

# Update
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, title:str, db:Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )
    todo.title = title
    
    db.commit()
    db.refresh(todo)
    
    return {
        "message":"Todo updated successfully",
        "data": todo
    }
    
# delete
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int, db:Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )
        
    db.delete(todo)
    db.commit()
    
    
    return{
        "message":"Todo deleted"
    }