# class Employee:
#     name = "Harry"
#     language = "py"
#     salary = 1200000

# harry = Employee()
# print(harry.name, harry.language)

# rohan = Employee()
# print(rohan.name, rohan.language)
class Employee:
    language = "py"  #This is a class attribute
    salary = 1200000

harry = Employee()
harry.name = "Harry"  #This is a object/ instance attribute
print(harry.name, harry.language, harry.salary)

rohan = Employee()
rohan.name = "Rohan Roro Robinson"
print(rohan.name, rohan.salary, rohan.language)

#Here name is object / instance attribute and salary and
# language are class attribute as they directly belong to class
