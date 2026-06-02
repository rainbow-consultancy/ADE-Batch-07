# generic functions / default functions / built in functions
# print("ddsbdhbsd".upper())


# user defined functions

lower_bound = 1
upper_bound = 100
res = []

# for i in range(lower_bound, upper_bound):
#     if i%2 == 0:
#       res.append(i)
# print(res)  


# Syntax 
# def function_name(optional params):
#     code logic
#     return result_value

# static function
# def greet_me():
#     return "Hey, good moring."

# print(greet_me())
# print(greet_me())
# print(greet_me())

# Dynamic function
def greet_me(name: str) -> str:
    return f"Hey {name}, good moring."

# print(greet_me("Sandeep"))
# print(greet_me("Ravi"))


# def get_even_nums(lower_bound: int, upper_bound: int) -> list:
#     res = []
#     for i in range(lower_bound, upper_bound):
#         if i%2 == 0:
#             res.append(i)
#     return res
    
# print(get_even_nums(100, 140))

def add(num1, num2):
    return num1 + num2

# print(add(10, 30))

# print(add(10))

def add(num1, num2, num3=0):
    print(num3)
    return num1 + num2 + num3

# print(add(10, 20))
# print(add(10, 20, 10))


# single line functions or lambda functions
lower_bound = 1
upper_bound = 50
is_even = lambda x: x%2==0
# res = [i for i in range(lower_bound, upper_bound) if is_even(i)]
# print(res)

print(is_even(3))
print(is_even(6))
