# OOP : Object orianted Proggraming

# 1 Inheritance - > ekta class er shob kichu arkta class e paoya like mother class : -> Child class hare mother is inherite.
# 2 Abstraction - > print("hello") do you know how print function work so print is abstraction .
# 3 encapsulation - > bundle of data and method or bundle of something ek sathe bundle kora ke encapsulation bole.
# 4 polymorphism - > print('ddd') / print(a) this kind of data are polymarphisam.


# class Employee:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         print(f'the employee name is {self.name} and the age is {self.age}')
#     def salary(self,amount):
#         current_salary = amount
#         print(current_salary)    

# E1 = Employee('Nahian', 23)        
# E2 = Employee('Rafi', 24)             
# E2.selary(50000)        
# E1.selary(20000)

# print(E2.age)

# class Employee:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         print(f'the employee name is {self.name} and the age is {self.age}')
#     def salary(self,amount):
#         self.salary = amount
#         print(self.salary)    

# E1 = Employee('Nahian', 23)        
# E2 = Employee('Rafi', 24)             
# E2.salary(50000)        
# E1.salary(20000)

# print(E2.salary)


# Note If Function Out of Class Its function if its not it is method


## Inheritance

class parent:
    speak = ['Bangla']
 

class chlid(parent):
    def __init__(self):
        super().__init__()
        self.speak.append('English')
        
chlid = chlid()
print(chlid.speak)        