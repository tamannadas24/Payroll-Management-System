from app.config.database import SessionLocal
from app.models.employee import Employee

def create_employee(name: str, department: str, designation: str, base_salary: float):
    session = SessionLocal()
    try:
        employee = Employee(
            name=name,
            department=department,
            designation=designation,
            base_salary=base_salary
        )
        session.add(employee)
        session.commit()
        session.refresh(employee)
        return employee
    finally:
        session.close()


def get_employee_by_id(emp_id: int):
    session = SessionLocal()
    try:
        return session.query(Employee).filter(Employee.emp_id == emp_id).first()
    finally:
        session.close()
