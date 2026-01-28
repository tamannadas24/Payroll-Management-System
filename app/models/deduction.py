from sqlalchemy import Column, Integer, Float, ForeignKey
from app.config.database import Base

class Deduction(Base):
    __tablename__ = "deductions"

    emp_id = Column(Integer, ForeignKey("employees.emp_id"), primary_key=True)
    tax = Column(Float)
    pf = Column(Float)
