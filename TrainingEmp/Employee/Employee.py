class Employee:
    def __init__(self, first_name, position, salary):
        self._salary = salary
        self.position = position
        self.first_name = first_name

    def increase_salary(self, amount):
        self.salary = + amount

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, amount):
        self._salary = amount


if __name__ == '__main__':
    e1 = Employee("mark", "zucken", 10000)
    e2 = Employee("elon", "musk", 15000)
    e3 = Employee("Obiwan", "JediMaster", 20000)
    e2.increase_salary(2000)
    eList = (e1, e2, e3)
    # for e in eList:
    #     if e.salary
    print(e2.salary)
