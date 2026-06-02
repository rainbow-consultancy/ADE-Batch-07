# list - comprehension

num_list = [1, 2, 3, 4, 5] # -> [1, 4, 9, 16, 25]
# res = []

# for i in num_list:
#     res.append(i**2)

# print(res)

# res = [i**2 for i in num_list]
# print(res)

# find out the square root of even number only that are in num_list 

num_list = [1, 2, 3, 4, 5] # -> [1, 4, 3, 16, 5]

res = [i**2 if (i%2==0) else i for i in num_list]
print(res)

