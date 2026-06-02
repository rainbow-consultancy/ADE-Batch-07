# loops

# 1. for loop
# 2. while loop

# syntax for loop

# for i in range(start=0, end, step=1):
#     code

# -> print 100 10 times

# for i in range(0, 10):
#     print(100)
    
# for i in range(0, 10, 3):
#     print(100)

# syntax of while loop

# while condition:
#     code

# i = 0
# while i < 5: # if the condition is true then it enters the while loop
#     print(100)
#     i = i + 1


nums = [1, 2, 3, 4, 5] # output -> [1, 4, 9, 16, 25]

result = []
# for i in range(0, len(nums)):
#     num = nums[i]**2
#     result.append(num)
# print(result)

# for num in nums:
#     result.append(num**2)
# print(result)  

# for i in range(1, 6):
#     print("*"*i)
    
# for i in range(6, 0, -1):
#     print("*"*i)

# print 2 table on to the console

# 2 * 1 = 2
# 2 * 2 = 4


# for i in range(1, 11):
#     print(f"2 * {i} = {2*i}")

# nested for loop
# 2, 3, 4, 5

# for i in range(2, 6):
#     for j in range(1, 11):
#         print(f"{i} * {j} = {i*j}")
#     print("--------------------------")
    
    

# String formater

# name = "Lokesh"
# age = 30
# # print("Hi, this is", name, "and I'm", age, "years old.")

# # method - 1 (.format())
# print("Hi, this is {0} and I'm {1} year's old.".format(name, age))
# print("Hi, this is {n} and I'm {a} year's old.".format(n=name, a=age))

# # method - 2
# print(f"Hi, this is {name} and I'm {age} year's old.")

# working of for loop
# for i in range(1, 6):
#     print(f"{i} - outer for loop")
#     for j in range(1, 6):
#         print(f"{j} - inner for loop")

alphas = ['a', 'b', 'c', 'd', 'e']
nums = [1, 2, 3, 4, 5]

# for alpha in alphas:
#     print(alpha)
    
# for num in nums:
#     print(num)
    
# I want to create a dictionary with alphas and nums together
# {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5}

# res = {}
# for alpha, num in zip(alphas, nums):
#     res[alpha] = num

# print(res)    
