# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, i, name, dept, base): self.id, self.name, self.dept, self.base = i, name, dept, base
    def calculate_salary(self): return self.base
    def display_info(self): print(f"{self.id:<5}{self.name:<10}{self.dept:<8}{type(self).__name__:<18}{self.calculate_salary():>10,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, i, n, d, base, bonus=0): super().__init__(i, n, d, base); self.bonus = bonus
    def calculate_salary(self): return self.base * 1.30 + self.bonus      # HRA 20% + DA 10%

class PartTimeEmployee(Employee):
    def __init__(self, i, n, d, rate, hours): super().__init__(i, n, d, 0); self.rate, self.hours = rate, hours
    def calculate_salary(self): return self.rate * self.hours

class Intern(Employee):
    def __init__(self, i, n, d, stipend, att): super().__init__(i, n, d, stipend); self.att = att
    def calculate_salary(self): return self.base * (1 if self.att >= 90 else self.att / 100)

staff = [FullTimeEmployee(1, "Sharma", "CS", 60000, 5000), FullTimeEmployee(2, "Iyer", "Maths", 55000),
         PartTimeEmployee(3, "Rahul", "Physics", 500, 80), Intern(4, "Aman", "CS", 10000, 95),
         Intern(5, "Pooja", "Lib", 8000, 70)]
print(f"{'ID':<5}{'Name':<10}{'Dept':<8}{'Type':<18}{'Salary':>10}")
for e in staff: e.display_info()                       # polymorphism
print("TOTAL PAYROLL:", f"{sum(e.calculate_salary() for e in staff):,.2f}")
