# AKANKSHA PRASAD
# RU-25-10124
# UNIT-3

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return (self.base_salary + self.hra +
                self.da + self.bonus)


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department,
                 stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = []

while True:
    print("\n===== EMPLOYEE PAYROLL MENU =====")
    print("1. Full Time Employee")
    print("2. Part Time Employee")
    print("3. Intern")
    print("4. Generate Payroll Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        salary = float(input("Base Salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))

        emp = FullTimeEmployee(
            emp_id, name, dept, salary, hra, da, bonus)

        employees.append(emp)
        print("Full-time employee added")

    elif choice == "2":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        rate = float(input("Hourly Rate: "))
        hours = float(input("Hours Worked: "))

        emp = PartTimeEmployee(
            emp_id, name, dept, rate, hours)

        employees.append(emp)
        print("Part-time employee added")

    elif choice == "3":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        stipend = float(input("Fixed Stipend: "))
        attendance = float(input("Attendance Percentage: "))

        emp = Intern(
            emp_id, name, dept, stipend, attendance)

        employees.append(emp)
        print("Intern added")

    elif choice == "4":
        total = 0

        print("\n===== MONTHLY PAYROLL REPORT =====")

        for emp in employees:
            emp.display_info()
            salary = emp.calculate_salary()

            print("Monthly Salary:", salary)
            print("-------------------------")

            total += salary

        print("Total Payroll Expenditure:", total)

    elif choice == "5":
        print("Program terminated")
        break

    else:
        print("Invalid choice")


      #  PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!> 

# ===== EMPLOYEE PAYROLL MENU =====
# 1. Full Time Employee
# 2. Part Time Employee
# 3. Intern
# 4. Generate Payroll Report
# 5. Exit
# Enter choice: 1
# Employee ID: E101
# Employee Name: Rahul
# Department: IT
# Base Salary: 30000
# HRA: 5000 
# DA: 3000
# Bonus: 2000
# Full-time employee added