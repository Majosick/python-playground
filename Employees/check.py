from Employees.Employee import Employee

if __name__ == '__main__':
    emp1 = Employee("mark", 10000, "product_owner")
    emp2 = Employee("luke", 15000, "dev")
    emp3 = Employee("peter", 20000, "qa")

    emp2.increas_salary(2000)

    list = [emp1, emp2, emp3]

    for emps in list:
        if emps.get_salary() <20000:
            print(f"{emps.get_name()} zarabia mniej niz 20000")
print("executeAnyways")
