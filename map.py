# numbers = [1, 2, 3, 4, 5]
# def double(x):
#     return x*2
# result=map(double,numbers)
# print(list(result))

# numbers = [1, 2, 3, 4, 5]
# def square(x):
#     return x**2
# result=map(square,numbers)
# print(list(result))


# numbers = [1, 2, 3, 4, 5]
# def adding(num):
#     return num+10
# result=map(adding,numbers)
# print(list(result))

# salaries = [20000, 25000, 30000, 40000]
# def salary(sal):
#     return (sal*10)/100+sal
# result=map(salary,salaries)
# print(list(result))

# names = ["rahul", "anjali", "vamsi"]
# def upletters(char):
#     return char.upper()
# result=map(upletters,names)
# print(list(result))

# names = ["rahul", "anjali", "vamsi"]
# def lenght(char):
#     return len(char)
# result=map(lenght,names)
# print(f"{list(result)}")

from functools import reduce
numbers = [5, 10, 15, 20, 25, 30, 35, 40]
greater=list(filter(lambda x:x>20,numbers))
multiply=list(map(lambda x:x*2,greater))
add=reduce(lambda x,y:x+y,multiply)
print(f"Filtered_list={greater}")
print(f"Mapped_list={multiply}")
print(f"Final_Sum={add}")
