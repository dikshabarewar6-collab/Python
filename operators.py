# # Input/output
# age = 28
# name = "Harsh"

# #m1
# print("hello your name is",name,"and your age is",age)
# #m2
# print(f"hello your name is {name} and your age is {age}")



# #you have to convert the data type while taking input
# age = int(input("Enter your age:"))
# name = input("your name is:")

# print(f"Your name is {name} age after 6 year will be {age + 6}")


# # #Operators

# # #Arithmatic operators
# # #( +, -, /, *, //, **, %)

# # print(10/5) # 2.0
# # print(10//5) # 2

# # print(5 * 3) # 15
# # print(5 ** 3) # 125


# p = int(input("Enter your value:"))
# r = float(input("Enter your value:"))
# t = float(input("Enter your value:"))

# # si = (p*r*t)/100

# # print(f"Simple interest will be {si}")

# p = int(input("Enter your value:"))
# r = float(input("Enter your value:"))
# t = float(input("Enter your value:"))

# ci = (p*(1+r/100)**t)-p

# print(f"Compound Interest will be {ci}")

# # comparison operator (==, !=, <, >, <=, >=)

# print(12 == 12)

# print(20 != 20.1)

# print(12 < 90)

# print(80 > 40)

# print(12 >= 12)

# print(25 <= 25)

# # Logical operator(and, or, not)

# # and = all the operations must be true if even one of the operation is false I will give false result

# print(12 == 12 and 40 > 30 and 40 != 67 and 40 == 40 and 23 > 20)

# # or = if all the operations are false I'll provide false but if even one operation is true I will provide True

# print(12 != 12 or 34 < 20 or 12 == 12)

# # not = I will convert true to false and false to true

# print(not 20 == 20)

# Assignment operator(+=, -=, *=, /=, //=, **=, %=)

# #a = a + 1 (a += 1)

# age = int(input("Enter your age :"))

# if age >= 18 :
#     print("you can vote")

# else:
#     print("you can not vote")


money = int(input("Enter your money:"))

if money == 10:
    print("mai ja rha chips khane")

elif money == 50:
    print("mai ja rha kinder joy lene")

elif money == 100:
    print("mai ja rha pizza lene")

else:
    print("kapde lenge") 


