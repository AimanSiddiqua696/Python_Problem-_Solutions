# Define an Employee class with attributes role, department and salary.
# This class also has a showdetails() method.
# Create an Engineer class that inherits properties from employee & has additional
# attributes:name & age
class Employee:
    def __init__(self,role , department , salary):
        self.role=role
        self.department=department
        self.salary=salary
    def showdetails(self):
        # return self.role,self.department,self.salary
        print("role:",self.role)
        print("department:",self.department)
        print("salary:",self.salary)
class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age 
        super().__init__("engineer","IT","75,000") 
engg1=Engineer("Elon Musk",40)
engg1.showdetails()  
# e1=Employee("accounts","finance","60,000")
# print(e1.showdetails())
# e2=Engineer("Mahpeker",25)
# print("name:",e2.name)
# print("age:",e2.age)
        