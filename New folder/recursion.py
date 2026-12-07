# robbit problem

# def fib(m):
#     if m == 0 or m == 1:
#         return 1
#     else:
#         return fib(m-1) + fib(m-2)

    
# print(fib(12))

# multiplication

def mul(a,b):
    if b == 1:
        return a
    else:
        return a + mul(a, b-1)
print(mul(5,4))

