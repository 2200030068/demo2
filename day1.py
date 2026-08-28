def student_details(name,age,course):
    print(f"{name} {age} {course}")
student_details("Rahul",20,"Python Full Stack")

def student_salary(name,salary=25000):
    total_salary=(20/100)*salary+salary
    print(f"Employee_Name:{name}")
    print(f"Salary:{total_salary}")
student_salary("Anjali")
student_salary("Rahul",40000)

def movie_info(movie_name,hero,rating):
    print(f"Movie_name:{movie_name}")
    print(f"Hero:{hero}")
    print(f"Rating:{rating}")
movie_info(rating=8.7,hero="Prabhas",movie_name="Salar")