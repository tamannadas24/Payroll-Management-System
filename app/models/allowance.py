from sqlalchemy import Column, Integer, Float, ForeignKey
from app.config.database import Base

class Allowance(Base):
    __tablename__ = "allowances"

    emp_id = Column(Integer, ForeignKey("employees.emp_id"), primary_key=True)
    hra = Column(Float)
    da = Column(Float)
    bonus = Column(Float)
