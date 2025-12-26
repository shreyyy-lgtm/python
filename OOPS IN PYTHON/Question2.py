class Employee:
     def __init__(self,role,department,salary):
            self.role = role
            self.department = department
            self.salary = salary
            
     def show_details(self):
                print(f"Role: {self.role}, Department: {self.department}, Salary: {self.salary}")
            
class Engineer(Employee):
    
         def __init__(self,name,age):
             self.name = name
             self.age = age
             super().__init__("engineer", "development", 70000)
            
e1 = Engineer("Alice", 30)
e1.show_details()  