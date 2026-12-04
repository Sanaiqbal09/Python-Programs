from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,employee_ID,name,department,salary):
        self.employee_ID = employee_ID
        self.name = name
        self.department = department
        self.__salary = salary
    @abstractmethod
    def calculate_bonus(self):
        pass
    
    def get_method(self):
        return self.__salary
    
    def set_method(self,salary):
        self.__salary = salary
        
    def display_details(self):
        print("Employee ID: ",self.employee_ID)
        print("Name: ",self.name)
        print("Department: ",self.department)
        print("Salary: ",self.get_method())
        
class Manager(Employee):
    def calculate_bonus(self):
        return self.get_method() * 0.20
    
class Developer(Employee):
    def calculate_bonus(self):
        return self.get_method() * 0.10
    
manager = Manager(101,"Zarya","Full Stack",100000) 
developer = Developer(201,"Hamna","AI",50000)


print("MANAGER DETAILS")
manager.display_details()
print("Bonus: ",manager.calculate_bonus())

print("DEVELOPER DETAILS")
developer.display_details()
print("Bonus: ",developer.calculate_bonus())

manager.set_method(2000000)
print("Updated Salary: ",manager.get_method())
print("Updated Bonus: ",manager.calculate_bonus())    
        