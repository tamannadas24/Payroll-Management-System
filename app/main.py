from app.services.employee_service import create_employee
from app.services.payroll_service import (
    add_allowances,
    add_deductions,
    generate_salary,
)

def menu():
    while True:
        print("\n=== Payroll Management System (ORM) ===")
        print("1. Add Employee")
        print("2. Add Allowances")
        print("3. Add Deductions")
        print("4. Generate Salary")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                emp = create_employee(
                    name=input("Name: "),
                    department=input("Department: "),
                    designation=input("Designation: "),
                    base_salary=float(input("Base Salary: "))
                )
                print(f"Employee created with ID: {emp.emp_id}")

            elif choice == "2":
                add_allowances(
                    emp_id=int(input("Employee ID: ")),
                    hra=float(input("HRA: ")),
                    da=float(input("DA: ")),
                    bonus=float(input("Bonus: "))
                )
                print("Allowances added successfully")

            elif choice == "3":
                add_deductions(
                    emp_id=int(input("Employee ID: ")),
                    tax=float(input("Tax: ")),
                    pf=float(input("PF: "))
                )
                print("Deductions added successfully")

            elif choice == "4":
                net = generate_salary(int(input("Employee ID: ")))
                print(f"Net Salary: {net}")

            elif choice == "5":
                print("Exiting system.")
                break

            else:
                print("Invalid choice. Try again.")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()
