from sqlalchemy import Column, Integer, Float, Date, ForeignKey
from app.config.database import Base
from datetime import date

class Payroll(Base):
    __tablename__ = "payroll"

    emp_id = Column(Integer, ForeignKey("employees.emp_id"), primary_key=True)
    net_salary = Column(Float)
    pay_date = Column(Date, default=date.today)
