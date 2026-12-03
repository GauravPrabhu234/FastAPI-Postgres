"""
Python will interact directly with PostGresSQL without any FastAPI routes or Endpoints
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine , text ,  Column, String, Integer
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# STEP-1 Get the URL from .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)

#STEP -2 Engine  = The road to the Database
engine = create_engine(DATABASE_URL)
with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"Connected to {version.split(",")[0]}")

# 1: .all() -> every row
# 2: .first() -> only the first row
# 3: .scalar() -> only the first value of the first row

"""
DeclarativeBase -> SQLAlchemy's parent class that gives "table powers" .
We make OUR OWN Base one , and every table inherits from it.
Like Pydantic : BaseModel gives Validation
Base : Gives table powers
"""

class Base(DeclarativeBase): # Helps to create a table
    pass

class StudentDB(Base):
    __tablename__ = "student_records"
    id     = Column(String,primary_key=True)
    name   = Column(String(50),nullable=False)
    age    = Column(Integer,nullable=False)
    marks  = Column(String,nullable=False)
    course = Column(String(50),nullable=False)
    email  = Column(String,unique=True,nullable=False)

#bind = engine -> Attach to : Create the table inside this db
Base.metadata.create_all(bind=engine)

# Step4: CREATING A SESSION ONE VISIT , OPEN , DO WORK , CLOSE
SessionLocal = sessionmaker(bind=engine)

db = SessionLocal()

if db.get(StudentDB, "S001") is None:
    db.add(StudentDB(id="S001",
                     name="Aarav Sharma",
                     age=25,
                     course = "Python",
                     marks=80,
                     email="Arav@example.com"))
    db.commit()


#Read it Back
"""for i in db.query(StudentDB).all():
    print(i.id, i.name, i.age, i.marks, i.course, i.email)"""


#Update
aarav = db.get(StudentDB, "S001")
aarav.course = "Django"
db.commit()
print(aarav.marks)
print(aarav.course)