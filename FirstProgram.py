# print("hello world!")

# a = 2
# b = 5

# sum = a + b
# print(sum)

# conditional statments

# age = int (input ("enter age :"))
# if ( age > 18) :
#     print("you should")
# elif (age == 18 ) :
#     print("can")
# else :
#     print ("cant")

# vote = ("yes" , "no")[age < 18]
# print(vote)

# practice 1
# first = int(input('enter first no :'))
# second = int(input("enter second no :"))

# sum = first + second
# print(sum)

# practice 2
# wap to input side a squaRE and print its area

# side = int(input("enter side of square :"))
# area = side * side
# print (area)

# # avarage of two float two no

# a = float(input("enter first :"))
# b = float(input("entert sencond :"))

# print("avg : ", (a+b)/2)

# a = int(input("enter a:"))
# b = int (input("enter b:"))
# print(("true","false")[a<b])

# string
# str = "i am king"

# print (str[1:5])
# print (str.endswith("ing"))
# print(str.capitalize())
# print(str.find("king"))
# print(str.count("k"))

# practice

# name = input("enter you name :")
# print (len(name))

# num = int (input ("enter number :"))

# if ( num % 2 == 0) :
#     print("num is sum")
# else :
#     print("num is odd")

# print(("odd" , "sum") [num % 2 == 0])

# a = int (input ("enter a first number :"))
# b = int (input ("enter a second number :"))
# c = int (input ("enter a third number :"))

# if (a >= b and a >= c) :
#     print("fist is largest")
# elif (b >= c) :
#     print("second is greatest")
# else :
#     print("third is largest")

# list = [5, 6, 7, 9, 4]

# list.append(1)
# print(list)

# list.sort()
# print(list)

# list .sort(reverse=True)
# print(list)

# list.reverse()
# print(list)

# list.insert(1,3)
# print(list)

# list.remove(5)
# print(list)

# list.pop(4)
# print(list)

# dish1 = input("enter your first fav dish")
# dish2= input("enter your secon dis")
# dish3= input("enter your third dish")

# fav_dishs = ( dish1, dish2, dish3 )
# print(fav_dishs)

# list1 = [1, 2, 3, 2, 1]
# list_cp = list1.copy()
# list_cp.reverse()
# print(("not pallindrom", "pallindrome")[list1 == list_cp])

# grade = ("c", "d", "a", "a", "b","b", "d")
# print(grade.count("a"))

# num = 100
# while num >= 1:
#     print(num)
#     num -= 1


# x = 1
# num = int(input("enter a num :"))
# while x <= 10 :
#     print(num * x)
#     x += 1

lists = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# i = 0
# while i < len(lists):
#     print(lists[i])
#     i += 1

# for el in lists:
 

#     print(el)
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi",self.name,"your avarage score is:",sum/3)
        
s1 = Student("tony stark", [99, 98, 97])
s1.get_avg()
        