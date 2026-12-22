class Employee:
    
    language="Python" # This is the class attributes 
    salary=1200000

    def getInfo(self):
      print(f"The language is {self.language}.The salary is {self.salary}")
    @staticmethod   
    def greet(self):
       print("Good Morning")  

harry=Employee()
#  harry.language="Javascript" # this is an instance  attributes
harry.greet()
#  harry.getInfo()
Employee.getInfo(harry)

