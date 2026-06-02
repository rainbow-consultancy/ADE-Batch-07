# conditional statements

# if True:
#     # code 
# else:
#     # code

# if condition = True:
#      # code
# else:
#     # code

# num1 = int(input("Enter any number: "))

# if num1 > 1:
#     print(num1, "is greater then 1")
# else:
#     print(num1, "is not greater then 1")

# if num1 < 0:
#     print(num1, "entered num1ber is less then 0 please enter only positive num1bers") 
# elif num1 > 1:
#     print(num1, "is greater then 1")
# elif num1 == 1:
#     print(num1, "is equal to 1")
# else:
#     print(num1, "is not greater then 1")  
    
    
# if num1 > 0:
#     print(num1)
    
# string formaters

num2 = 1

# if num1 > num2:
#     print(num1, "is greater then", num2)
    

# method 1
# if num1 > num2:
#     print("{0} is greater then {1}".format(num1, num2))

# if num1 > num2:
#     print("{a} is greater then {b}".format(a=num1, b=num2))
    
# method 2
# if num1 > num2:
#     print(f"{num1} is greater then {num1}")

# nested conditional statements

age = 15
salary = 45000

# if age >= 18:
#     print("Adult")
#     if salary >= 30000:
#         print("Eligible for loan")
#     else:
#         print("Adult but not eligible due to his income level")
# else:
#     print("Teenager, not eligible for loan")
    
    
# if age >= 18 and salary >= 30000:
#     print("Eligible for loan")
# else:
#     print("Not Eligible")
    
result = "Eligible for loan" if (age >= 18 and salary >= 30000) else "Not Eligible"
print(result)

    