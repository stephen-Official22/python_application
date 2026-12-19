# name = input("enter your name: ")
# age = int(input("enter your age: "))
# email = input("enter your email: ")
# print ("\n Registration Details:")
# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"Email: {email} ")

# print(type(age))


def analyze_salary(salaries):
    total =0

    highest = salaries[0] 
    lowest = salaries[0] 

    for salary in salaries:
        total += salary

        if salary > highest:
            highest = salary

        elif salary < lowest:
            lowest = salary
            # count the workers
            employee = len(salaries)

        # calculate the average 
        average  = total / employee


        # return our answer 
        return{
            "highest": highest,
            "lowest": lowest,
            "Average": average,
            "employee": employee,

        }
salaries = [2500,4000,3500,5000,3000]
result = analyze_salary(salaries)

print(result)