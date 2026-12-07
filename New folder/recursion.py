# robbit problem

# def fib(m):
#     if m == 0 or m == 1:
#         return 1
#     else:
#         return fib(m-1) + fib(m-2)

    
# print(fib(12))

# multiplication

# def mul(a,b):
#     if b == 1:
#         return a
#     else:
#         return a + mul(a, b-1)
# print(mul(5,4))

# pallindrome

# def palin(text):
#     if len(text) <= 1:
#         print("pallindrome")
#     else:
#         if text[0] == text[-1]:
#             palin(text[1:-1])
#         else:
#             print("not a pallindrome")
# palin("madam")
# palin("rajendra")
# palin("Spaces")

# factorial

def fact(number):
    if number == 1:
        return 1
    else:
        return number * fact(number-1)
print(fact(5))