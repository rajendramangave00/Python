# a = lambda x,y:x+y
# print(a(4,5))

# b = lambda x:x**2
# print(b(3))

# higher order function

# def return_sum(func,L):
    
#     result = 0
    
#     for i in L:
#         if func(i):
#             result = result + i
#     return result
        
        
# L = [11,14,21,23,56,78,45,29,28]

# x = lambda x:x%2 == 0
# y = lambda y:y%2 != 0
# z = lambda z:z%3 == 0

# print(return_sum(x,L))
# print(return_sum(y,L))
# print(return_sum(z,L))

# map

# L = [1,2,3,4,5,6]
 
# print(list(map(lambda x:x**2,L)))
# print(list(map(lambda x:x%2 == 0,L)))


# filter
# fruits = ["orange","apple","mango"]
# print(list(filter(lambda fruit:'e'in fruit,fruits)))


# reduce
# import functools

# L = [11,25,45,52,10,32]
# print(functools.reduce(lambda x,y:x if x>y else y,L))

# list comprehention

# L = [1,2,3,4,5,6,7]

# L2 = [i**2 for i in L]
# print(L2)

# L3 = [i-1 for i in range(1,100) if i%2 == 0]
# print(L3)

# dictionary comprehention

# D = {"Name":"Raj","Gender":"Male","Age":21}

# D1 = {key:value for key,value in D.items() if len(key) > 3}
# print(D1)
    
L = [1,2,3,4,5,6,7]

D2 = {item:item**2 for item in L}
print(D2)