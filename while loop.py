# num = 1221
# copy = num 
# reverse = 0
# while num > 0:
#     last = num % 10
#     reverse = reverse * 10 + last
#     num = num // 10
# if copy == reverse:
#     print(f"{copy} is a palindrome number")
# else:
#     print(f"{copy} is not a palindrome number")

# # string
# name = "Mohit"
# print(name[::-1])
# print(len(name))
# print(name.upper())
# print(name.lower())

# name = "PyThon"
# lower = ""
# upper = ""
# for i in name:
#     if i.islower():
#         lower += i
#     else:
#         upper += i
# print(lower+upper)

# val = int(input("Enter a num:"))

# if val>=80 and val<=100:
#     print("grade A")
# elif val>=60 and val<80:
#     print("grade B")
# else:
#     print("fail")

# count = 0
# for i in range(1,101):

#     if i % 3 == 0 and i % 5 == 0:
#         count += 1
# print(count)


#Que. Number Armstrong or not.
#num = 153
# copy = num
# power = len(str(num))
# sum = 0
# while num > 0:
#     last = num % 10
#     sum = sum + last**power
#     num = num // 10
# if copy == sum:
#     print(f"{copy} is an armstrong number")
# else:
#     print(f"{copy} is not an armstrong number")


# Que. perfect number or not
# num = 6
# sum = 0
# for i in range(1,num):
#     if num % i == 0:
#         sum += i

# if sum == num:
#     print(f"{num} is a perfect number")
# else:
#     print(f"{num} is not a perfect number")

rows = 5
for i in range(1, rows + 1):
    print("*" * i)




