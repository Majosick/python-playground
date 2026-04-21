class Employee:
    def __init__(self, first_name, salary, position):
        self.first_name = first_name
        self.salary = salary
        self.position = position

    def increas_salary(self, amount):
        self.salary += amount

    def get_name(self):
        return self.first_name

    def get_salary(self):
        return self.salary