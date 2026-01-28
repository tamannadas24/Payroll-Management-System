from sqlalchemy import Column, Integer, String, Float
from app.config.database import Base

class Employee(Base):
    __tablename__ = "employees"

    emp_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    department = Column(String(50))
    designation = Column(String(50))
    base_salary = Column(Float, nullable=False)
