# def division(a,b):
#     if b==0:
#         print("Cannot divide by zero")
#         return 
#     return a/b
# result1=division(10,5)
# result2=division(10,0)
# print(result1)

# def login(user_name,password):
#     if user_name != "admin" or password != "python123":
#         print("Invalid credentials")
#         return 
#     print("Login Successfull")
# result1=login("admin","python123")
# result2=login("adminroot","python123")

# def register(age):
#     if age<18:
#         print("Registration failed")
#         return 
#     print("Registration successfull")
# register(19)
# register(14)

# square=lambda x: x**2
# print(square(8))

# largest=lambda x,y:x if x>y else y
# print(largest(10,35))

# even_check=lambda x:"even" if x%2==0 else "odd"
# print(even_check(9))

# grade_pass=lambda marks:"Pass"if marks>=35 else "Fail"
# print(grade_pass(41))
# print(grade_pass(31))

# def greet(name):
#     print("Hello",name)
# def execute(function,name):
#     return function(name)
# execute(greet,"Rahul")

# def add(a,b):
#      return a+b
# def sub(a,b):
#     return a-b
# def multiply(a,b):
#     return a*b
# def calculate(operation,a,b):
#     return operation(a,b)
# result=calculate(add,10,20)
# print(result)

# def welcome(name):
#     print("Welcome",name)
# def display(function,name):
#     return function(name)
# display(welcome,"Alice")

# numbers = [2, 4, 6, 8, 10]
# result=map(lambda x:x**2,numbers)
# print(f"After Adding squares:{list(result)}")

# names = ["rahul", "anita", "john", "kiran"]
# result=map(lambda name:name.upper(),names)
# print(list(result))

# marks = [60, 72, 81, 45, 90]
# result=map(lambda mark:mark+5,marks)
# print(list(result))

# cities = ["Delhi", "Mumbai", "Chennai", "Hyderabad"]
# result=map(lambda cities:len(cities),cities)
# print(list(result))

# temperatures = [0, 10, 20, 30, 40]
# result=map(lambda c:(c*9/5)+32,temperatures)
# print(list(result))

def addition(a, b):
    return a + b
def subtraction(a, b):
    return a - b
def multiplication(a, b):
    return a * b
def division(a, b):
    if b == 0:
        print("Cannot divide by zero")
        return
    return a / b
def calculate(operation, a, b):
    return operation(a, b)
operations={
    "1":addition,
    "2":subtraction,
    "3":multiplication,
    "4":division
}
while True:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")
    choice=input("Enter your choice:")
    if choice=="5":
        print("You are existed from the loop")
        break
    if choice not in operations:
        print("Please Enter the valid operations")
        continue
    a=int(input("Enter first number="))
    b=int(input("Enter second number="))
    operation=operations[choice]
    result=calculate(operation,a,b)
    print(result)


