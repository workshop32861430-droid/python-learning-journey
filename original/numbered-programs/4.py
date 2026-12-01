# 24th November 2026 (2)
#Employee Payroll Management System
class Employee:
    def __init__(self, e_ID, name, designation, salary):
        self.e_ID = e_ID
        self.name = name
        self.designation = designation
        self.salary = salary

company = []

print("========= EMPLOYEE PAYROLL SYSTEM =========")
print("\n1. Add Employee")
print("2. Display Payslip")
print("3. Search Employee")
print("4. Display All Employees")
print("5. Exit")

while True:
    print()
    option = input("Enter your choice: ").strip()

    match option:
        case "1":
            e_ID = input("\nEnter Employee ID: ").strip()
            name = input("Enter Employee Name: ").strip()
            designation = input("Enter Designation: ").strip()
            salary = float(input("Enter Basic Salary: ").strip())
            company.append(Employee(e_ID, name, designation, salary))
            print("\nEmployee added successfully!")

        case "2":
            search_id = input("\nEnter Employee ID: ").strip()
            for emp in company:
                if emp.e_ID == search_id:
                    hra = emp.salary * 0.20
                    da = emp.salary * 0.10
                    pf = emp.salary * 0.12
                    gross_salary = emp.salary + hra + da
                    net_salary = gross_salary - pf

                    print("\n=========== EMPLOYEE PAYSLIP ===========")
                    print(f"\nEmployee ID     : {emp.e_ID}")
                    print(f"Employee Name   : {emp.name}")
                    print(f"Designation     : {emp.designation}")
                    print(f"\nBasic Salary    : Rs. {emp.salary:,.0f}")
                    print(f"HRA (20%)       : Rs. {hra:,.0f}")
                    print(f"DA (10%)        : Rs. {da:,.0f}")
                    print(f"PF (12%)        : Rs. {pf:,.0f}")
                    print("\n----------------------------------------")
                    print(f"Gross Salary    : Rs. {gross_salary:,.0f}")
                    print(f"Net Salary      : Rs. {net_salary:,.0f}")
                    print("----------------------------------------")
                    break
            else:
                print("\nEmployee not found.")

        case "3":
            query = input("\nEnter Employee ID or Name to search: ").strip().lower()
            found = False
            for emp in company:
                if query == emp.e_ID.lower() or query in emp.name.lower():
                    print(f"\nID: {emp.e_ID} | Name: {emp.name} | Designation: {emp.designation} | Basic: Rs. {emp.salary:,.0f}")
                    found = True
            if not found:
                print("\nEmployee not found.")

        case "4":
            print("\n=========== ALL EMPLOYEES ===========")
            if not company:
                print("No employees found.")
            else:
                for emp in company:
                    print(f"ID: {emp.e_ID} | Name: {emp.name} | Designation: {emp.designation} | Basic: Rs. {emp.salary:,.0f}")

        case "5":
            print("\nThank you!")
            break

        case _:
            print("\nInvalid choice. Please enter 1-5.")