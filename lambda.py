# lambda functions

# def add(a, b):
#     return a+b

# add = lambda a, b: a+b
# print(add(10, 40))


# map -> which is used to apply a function to every item in a list/iterable

nums = [1, 2, 3, 4, 5] # [1, 4, 9, 16, 25]

def square_roots(numers: list) -> list:
    res = []
    for i in numers:
        res.append(i**2)
    return res

result = list(map(lambda x: x**2, nums))
# print(result)


# Consider I have a list which has value of money, I want to add 10% interest and show the result in same list
money = [1000, 3000, 5000] # [1100, 3300, 5500]

res_int = list(map(lambda x: int(x+x*0.10), money))
# print(res_int)


# filter with lambda -> used to select only the matching values

# -> filter the list given, only odd values should be present

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9] # -> [1, 3, 5, 7, 9]

odds = list(filter(lambda x: x%2!=0, nums))
# print(odds)

# odds = list(map(lambda x: x%2!=0, nums))
# print(odds)

# reduce with lambda -> reduces the entire list into a single num/value

from functools import reduce

# -> calculate the cumulative of sum of all the items in a given list

# nums = [1, 2, 3, 4, 5, 6, 7] # -> 15

# res = reduce(lambda x, y: x+y, nums) 
# print(res)

# --> find the maximum number in the given list

numbers = [3, 1, 6, 30, 23, 65, 45, 90, 76,39, 0, 1, 2, 290, 450, 453, 678, 0, 5]
# print(sorted(numbers)[-1])

max_num = reduce(lambda a, b: a if a > b else b, numbers)
print(max_num)

