# indexes 
# 1. string indexes

# comments - these are excluded from execution, 
# and this comments are useful for adding decscriptions to your code

# Single line comments


"""
multi line
comments
ksnfjndfkjmd
fjdnff
"""

name = "Python" # --> 0-P, 1-y, 2-t, 3-h, 4-o, 5-n

# When you want to extract specific charecter by its index position
# print(name[1])
# print(name[2])

# When you want to extract a specific sub-string from a string variable
# syntax -> var[start, end_pos+1]

name = "Good Evening"  # --> E - 5
# print(name[0:3]) # --> 0,1,2

# print only Evening part from the name var
print(name[5:12])
print(name[5:])

# print only Good part from the name var
print(name[0:5])

# complete syntax for indexing - var[start, end_pos+1, step=1]
print(name[0:5:2])
print(name[0:5:3])


print(name[:])
print(name[:5])

print(name[::2])

# negative indexing

name = "Good Evening" # --> -1:g, -2:n, -3:i, -4:n, -5:e etc.,
print(name[11])
print(name[-1])

print(name[-1:-8:-1])

print(name[-9::-1])
print(name[::-1])


# non-premitive datatypes

# indexing will work for list and tuple

nums = [1, 2, 3, 5, 6, 7]
print(nums[0])
print(nums[2:])

nums = ('q', 'w', 'e', 'r', 't', 'y')
print(nums[-1:-4:-1]) # -> ytr

# set's won't support indexing because sets are unordered datatype

# dict - not supported
info = {'id': 100, 'name': 'Lokesh'}
# print(info[0])
