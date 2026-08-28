# square=lambda x:x**2
# print(square(5))

# cube=lambda x: x**3
# print(cube(5))

# double=lambda x: x*2
# print(double(5))

# triple=lambda x: x*3
# result=triple(5)
# print(result)

# add=lambda x,y:x+y
# print(add(10,10))

# sub=lambda x,y:x-y
# print(sub(10,2))

# multiply=lambda x,y:x*y
# print(multiply(2,3))

# even_check=lambda x: "even" if x%2==0 else "odd"
# print(even_check(10))

# numbers = [1, 2, 3, 4, 5]
# result=(map(lambda x: x*2,numbers))
# print(list(result))

# numbers = [1, 2, 3, 4, 5]
# result=map(lambda x: x**2,numbers)
# print(list(result))

# numbers = [1, 2, 3, 4, 5]
# result=map(lambda x: x+10,numbers)
# print(list(result))

# salaries = [20000, 25000, 30000, 40000]
# result=map(lambda salary:salary*10/100+salary,salaries)
# print(f"Total salary adding the 10% salary:{list(result)}")

# names = ["rahul", "anjali", "vamsi"]
# result=map(lambda names: names.upper(),names)
# print(list(result))

names = ["rahul", "anjali", "vamsi"]
result=map(lambda name:len(name),names)
print(list(result))