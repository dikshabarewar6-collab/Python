# def greet():    #function defining
#     print("Hello World")
# greet()         #function call
# greet()         #function call
# greet()         #function call

# def greet(): 
#     name = input("Enter your name:")
#     print(f"Hello {name}!")
# greet()

# def greet(name): #Parameters
#     print(f"Hello {name}!")
# greet("Diksha") #Argument
# greet("Ram")

# Que. print greatest between 2 variables
# def greatest():
#     a = int(input("Enter a num:"))
#     b = int(input("Enter a num:"))

#     if a>b:
#         print(a)
#     else:
#         print(b)

# greatest()

# Que. check palindrome
# def string():
#     name = "madam"
#     reverse = name[::-10]
#     if name == reverse:
#         print(f"{name} is palindrome")
#     else:
#         print(f"{name} is not palindrome")
# string()

# def add():
#     a = 10
#     b = 20
#     return a+b # return process krke function me wapas chale jata h
# print(add())# sirf function ko call krne se value print nhi hogi

# def greet():
#     return "Hello"
# print(greet())



# def greet():
#     return "Hello"

# def add():
#     print(greet())
#     a = 10
#     b = 20
#     return a + b

# print(add())



# def add(a,b): #function define krte waqt parameters
#     print(a+b)
# add(10,20)  #function call krte waqt arguments

#type hinting
# def add(a : int, b : int):
#     print(a + b)
# add("diksha", "sakshi")
# add(10,20)
# add(10,2.5)                                                                                                                                                                                                                                                                                                                            


# def add(a,b=0): #default parameter
#     print(a+b)
# add(10)
# add(10,20)

def factorial(n : int):
    fact = 1
    for i in range(1,n+1):
        fact = fact*i
    return fact
print(factorial(5))