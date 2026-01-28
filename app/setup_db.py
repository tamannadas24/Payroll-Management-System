from app.config.database import Base, engine

# Import all models
from app.models.employee import Employee
from app.models.allowance import Allowance
from app.models.deduction import Deduction
from app.models.payroll import Payroll

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")

if __name__ == "__main__":
    create_tables()
