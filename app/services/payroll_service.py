from app.config.database import SessionLocal
from app.models.allowance import Allowance
from app.models.deduction import Deduction
from app.models.payroll import Payroll
from app.models.employee import Employee


def add_allowances(emp_id: int, hra: float, da: float, bonus: float):
    session = SessionLocal()
    try:
        allowance = Allowance(
            emp_id=emp_id,
            hra=hra,
            da=da,
            bonus=bonus
        )
        session.add(allowance)
        session.commit()
    finally:
        session.close()


def add_deductions(emp_id: int, tax: float, pf: float):
    session = SessionLocal()
    try:
        deduction = Deduction(
            emp_id=emp_id,
            tax=tax,
            pf=pf
        )
        session.add(deduction)
        session.commit()
    finally:
        session.close()


def generate_salary(emp_id: int):
    session = SessionLocal()
    try:
        employee = session.query(Employee).filter(Employee.emp_id == emp_id).first()
        allowance = session.query(Allowance).filter(Allowance.emp_id == emp_id).first()
        deduction = session.query(Deduction).filter(Deduction.emp_id == emp_id).first()

        if not employee or not allowance or not deduction:
            raise ValueError("Incomplete salary data")

        net_salary = (
            employee.base_salary
            + allowance.hra
            + allowance.da
            + allowance.bonus
            - deduction.tax
            - deduction.pf
        )

        payroll = Payroll(
            emp_id=emp_id,
            net_salary=net_salary
        )

        session.add(payroll)
        session.commit()

        return net_salary
    finally:
        session.close()
