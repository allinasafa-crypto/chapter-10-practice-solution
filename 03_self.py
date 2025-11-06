class Employee:
    language = "Python"  #This is a class attribute
    salary = 1200000


    def getInfo(self):
        print(f"The language is {self.language}.The salary is {self.salary}")

    def greet(self):
        print("Good Morning")

    @staticmethod
    def greet():
        print("Good Morning")


harry = Employee()
harry.language = "JavaScript"  #This is a object/ instance attribute

harry.getInfo()
# Employee.getInfo(harry)
harry.greet()
