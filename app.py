# # PYTHON ONE SHOT CRASH COURSE
# a="jafar"
# print(len(a))
# print(a[0])
# print(a[0:3])
# b=" sultan"
# c=a+b
# print(c)
# d=f"{a} {b}"
# print(d)
# print(a.upper())
# print(c.upper())
# print(len(c))
# print(c.replace("j","J"))
# e=1+2j
# f=3
# print(e+f)
# x=10
# x = x+3
# print(x)
# g=abs(-5)
# print(g)
# h=round(3.56789,4)
# print(h)
# import math
# i= math.sqrt(16)
# print(i)
# print(10>5)
# print("bag">"BAG")
# print(ord("b"))
# print(chr(98))
# temp=int(input("Enter temperature in Celsius: "))
# if temp>30:
#     print("It's a hot day")
# elif temp<10:
#     print("It's a cool day")
# else:
#     print("It's a pleasant day")
# age=int(input("Enter your age: "))
# message="You are eligible to vote" if age>=18 else "You are not eligible to vote"
# print(message)
# high_income= input("Is your income high? (yes/no): ")
# good_credit= input("Do you have good credit? (yes/no): ")
# if high_income == "yes" and good_credit == "yes":
#     print("Eligible for loan")
# else:
#     print("Not eligible for loan")
# succsessful_login = False
# for attempt in range(3):
#     if succsessful_login:
#         print("Login successful")
#         break
#     else:
#      print("Login failed. Try again.")   
# # nested loops
# for x in range(5):
#     for y in range(3):
#         print(f"({x},{y})")
# for x in "hello":
#     print(x)
# for y in range(3):
#     print("Attempt", y+1)
# numbers = [1, 2, 3, 4, 5]
# for number in numbers:
#     print(number)
# number=100
# while number>0:
#     print(number)
#     number=number-10
# a= int(input("Enter first number: "))
# b= int(input("Enter second number: "))
# def gmean(a,b):
#     mean=(a*b)/(a+b)
#     print(mean)
# print(gmean(a,b))
# def F(a,b):
#     B=(a+b)/2
#     print(B)
# F(10,20)
# #F STRINGS
# name="jafar"
# country="india"
# letter="hey,my name is {} and I am from {}".format(name,country)
# print(letter)
# print(f"hey,my name is {name} and I am from {country}")
# name="jafar"
# country="india"
# letter=f"hey,my name is {name} and I am from {country}"
# print(letter)
# print(f"{2*30}")
# print(type(f"{2*30}"))
# '''my name is jafar and I am from india'''
# def square(n):
#     print(n**2)
# square(10)
# def square(num):
#     print(num*num)
# square(5)
# '''my name is jafar'''
# print(__doc__)
# #with change in docstring the output may change but change in cooment there is no change in output
# #pep 8 :best practices for writing python code
# #recursiion
# #factorial(n)=n*factorial(n-1)
# def factorial(n):
#     if n==0 or n==1:
#         return 1   
#     else:
#         return n*factorial(n-1)
# print(factorial(5))
# #Fibonacci sequence
# def fibonacci(n):
#     if n <= 0:
#         return []
#     elif n == 1:
#         return [0]
#     elif n == 2:
#         return [0, 1]
#     else:
#         fib_sequence = [0, 1]
#         for i in range(2, n):
#             next_number = fib_sequence[i - 1] + fib_sequence[i - 2]
#             fib_sequence.append(next_number)
#         return fib_sequence
# print(fibonacci(10))
# def a(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return a(n - 1) + a(n - 2)
# print(a(10))
# #set is a collection of unique elements,don't follow order and are mutable
# set1={1,2,3,4,5}
# set2={4,5,6,7,8}
# print(set1.union(set2))
# print(set1.intersection(set2))
# j={}
# print(type(j))
# k=set()
# print(type(k))
# a={"india","pakistan","sri lanka","bangladesh","afganistan"}
# b={"australia","england","newzealand","india","pakistan"}
# c=a.intersection(b)
# print("Teams that will play world cup are:",c)
# #symetric difference=a union b - a intersection b
# # d=a.symmetric_difference(b)
# d=a.symmetric_difference(b)
# print("Teams that will not play world cup are:",d)
# from os import remove


# from turtle import clear


# a={1,2,3,4,5}
# b={4,5,6,7,8}
# print(a-b)#difference
# print(a|b)#union
# print(a&b)#intersection
# print(a^b)#symmetric difference
# print(a.isdisjoint(b))#returns true if no common elements
# print(a.issubset(b))#returns true if a is subset of b
# print(a.issuperset(b))#returns true if a is superset of b   
# b.add(9)
# a.update(b)
# print(a)
# print(a.pop())#removes random element from set
# print(a)
# print(b)
# a.remove(5)
# print(a)
# #remove shows error if element is not present in set but discard does not show error
# a.discard(10)
# #del a removes the set completely
# #cleared a.clear() removes all elements from set &prints a empty set
# del a
# print(a)
# a.remove(3)
# print(a)
# b.clear()
# print(b)
# if 2 in a:
#     print("yes")
# else:
#     print("no")
# #dictionary is a collection of key value pairs,keys are unique and immutable but values can be mutable
# dict1={"name":"jafar","age":20,"country":"india"}
# print(dict1["name"])
# print(dict1)
# # info.keys() returns all keys in dictionary
# # info.values() returns all values in dictionary
# a={"name":"jafar","age":20,"country":"india"}
# a.clear()
# print(a)
# a.popitem()##removes last inserted item
# print(a)
# ep1={122:45,123:67,124:89}
# ep2={125:90,126:78,127:56}
# ep1.update(ep2)
# print(ep1)
# print(type(ep1[122]))
# del ep1[123]
# print(ep1)
# fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana']
# print(fruits.count('apple'))
# print(fruits.count('tangerine'))
# print(fruits.index('banana'))
# print(fruits.index('banana', 4))  # Find next banana starting at position 4
# fruits.reverse()
# print(fruits)
# (fruits.append('grape')) #adds a new itwem to the end of the list
# print(fruits)
# fruits.sort()#arranges the list in ascending order
# print(fruits)
# fruits.pop()#removes the last item from the list
# print(fruits)
# a={x: x**2 for x in (2, 4, 6)}
# print(a)
# for i in range(1, 6):
#     print(i)
# else :
#     print("Loop completed successfully")
# t=int(input("no.of test cases: "))
# for i in range(t):
#     h,m=map(int,input("Enter the time in hours and minutes: ").split())
#     ans=(24-h)*60-m
#     print("time left for new years is:", ans)
# for i in range(1, 6):
#     print(i)
# else:
#     print("Loop completed successfully")
# for i in []:
#     print(i)
# else:
#     print("sorry,no i"  )
# for i in range(6):
#      print(i)
#      if i == 3:
#         break
# else:
#     print("Loop completed successfully")
# i=0
# while i<6:
#     print(i)
#     i += 1
#     if i == 3:
#         break
# else:
#     print("Loop completed successfully")
# for i in range(6):
#     print("it's our {} attempt".format(i+1))
# a=input("enter a no: ")
# print(f"multiplication table of {a} is:")
# try:
#     for i in range (1,11):
#         print(f"{int(a)}X{i}={int(a)*i}")
# except Exception as e:
#       print("error:",e)   
# print("program completed successfully")
# t=int(input("enter no of test cases: "))
# for i in range(t):
#     try:
#         num=int(input("enter a number: "))
#         a=[1,2,3,4,5]
#         print(a[num])
#     except ValueError:
#         print("invalid input")
#     except IndexError:
#          print("index out of range")
# from cmath import sqrt
# print(sqrt(16))
# try:
#     i=[1,2,3,4,5]
#     l=int(input("enter index: "))
#     print(i[l])
# except IndexError:
#     print("index out of range")
# finally:
#     print("program completed successfully")
# def fun1():
#     try:
#         l=[1,5,6,7,8]
#         index=int(input("enter index: "))
#         print(l[index])
#         return 1
#     except IndexError:
#         print("index out of range")
#         return 0
#     except ValueError:
#         print("invalid input")
#         return 2
#     finally:
#         print("program completed successfully")

# x=fun1()
# print(x)
## finally block is always executed whether exception occurs or not and it is executed before return statement
# a=(input("enter a number btw 5 and 10  or type 'quit': "))
# if a=="quit" :
#     exit
# elif (int(a)<5 or int(a)>10) :
#     raise ValueError("number should be between 5 and 10")
## KBC
# question1=input('''who is the prime minister of india
# a="narendra modi"
# b="kajeriwal"
# c="rahul gandhi"
# d="mamta" 
# ''')
# if question1=="a":
#     print("correct answer")
#     e1=1000
# else:
#     print("wrong answer")
# question2=input('''who is footballer?
# a=cristano 
# b=smith
# c=viral
# d=bravo
# ''')
# if question2=="a":
#     print("correct answer")
#     e2=2000
# else:
#     print("wrong answer")
##short hand if else
# a=330
# b=3303
# print("A") if a>b else print("=") if a==b else print("B")
# c=9 if a>b else 0
# print(c)
# marks=[12,56,32,98,12,45,1,4]
# index=0
# for mark in marks:
#     print(mark)
#     if(index==3):
#         print("ali,awesome!")
#     index +=1
# for index,mark in enumerate(marks):
#     print(mark)
#     if(index==3):
#         print("jafar,awesome")
#         index +=1
## enumerate helps to loop over a sequence.
# import math
# print(math.floor(4.3))
# print(math.sqrt(16))
# from math import sqrt,pi
# result = sqrt(9)*pi
# print(result)
# from math import *
# print(sqrt(16)*pi)
# from math import sqrt as r , log2 as l
# print(r(16)*l(4))
# import math as m
# print (m.sqrt(8))
# import math
# print(dir(math))
# #dir:tells all the functions in it
# def welcome():
#     print("Heartiest welcome to everyone")
# welcome()
# from mine import square,cube
# print(square(2),cube(3))
## you can make ur own file and define as many funtion as you can and import it for convienence
# import mine
# mine.welcome()
# from mine import welcome
# print(welcome())
##to make your own code 

# import random
# import string

# message = input("Enter your message: ")
# words = message.split(" ")

# mode = input("Enter 1 to encode or 2 to decode: ")

# result = []

# if mode == "1":
#     for word in words:

#         if len(word) >= 3:
#             first = word[0]
#             new_word = word[1:] + first

#             prefix = ''.join(random.choices(string.ascii_letters, k=3))
#             suffix = ''.join(random.choices(string.ascii_letters, k=3))

#             new_word = prefix + new_word + suffix

#         else:
#             new_word = word[::-1]

#         result.append(new_word)

# elif mode == "2":
# for word in words:

#         if len(word) >= 7:
#             new_word = word[3:-3]
#             new_word = new_word[-1] + new_word[:-1]

#         else:
#             new_word = word[::-1]

#         result.append(new_word)

# else:
#     print("Invalid choice!")

# if mode == "1" or mode == "2":
# print("Result:", " ".join(result))
# from jafar import reverse as rev 
# print(rev('jafar'))
# import string
# import random
# word=input("enter a word:")
# new_word = word[1:]+word[0]
# print(new_word)
# prefix = ''.join(random.choices(string.ascii_letters, k=3))
# suffix = ''.join(random.choices(string.ascii_letters, k=3))
# print(suffix)
# print(prefix)
# code= prefix + new_word + suffix
# print(code)
##Write a small program that reverses a word if its length is less than 3, otherwise moves its first character to the end.
# word=input("enter a word")
# if len(word)>3 :
#     print(word[1:]+word[0])
# else :
#     print(word[::-1])
##split converts a sentence into list with elemnts as letters 
# message="what you want to say "
# words=message.split()
# ##append adds an element in the list
# words.append('jafar')
# print(words)
# import string
# #Property	Meaning
## string.ascii_lowercase	a to z
## string.ascii_uppercase	A to Z
# #string.ascii_letters	a to z and A to Z
# #string.digits	0 to 9
# #string.punctuation	Special symbols
# print(string.ascii_lowercase)
# print(string.ascii_uppercase)
# print(string.ascii_letters)
# print(string.digits)
# print(string.punctuation)
# import random
# print(random.randint(1,10))
# import random
# import string

# letters = string.ascii_letters

# print(random.choices(letters, k=3))
##"".join(list)--it joints elements of list 
# list=["my","name","is","jafar"]
# sentence= " ".join(list)
# ex="-".join(list)
# print(ex)
# print(sentence)
# import random
# import string
# letters = string.ascii_letters
# code = ''.join(random.choices(letters, k=3))
# print(code)
# import string
# import random
# word="hello"
# new_word=word[1:]+word[0]
# print(new_word)
# prefix = ''.join(random.choices(string.ascii_lowercase, k=3))
# suffix = ''.join(random.choices(string.ascii_lowercase, k=3))
# code=prefix+new_word+suffix
# print(code)
# decode=input("enter your words: ")
# list=decode.split()
# for word in list:
#     if len(word)<=6 :
#         a=word[::-1]
#     else:
#         a=word[3:-3]
#         a=a[-1]+a[:-1]
#     print(a)

# decode = input("Enter your encoded words: ")

# words = decode.split()

# for word in words:

#     if len(word) <= 7:
#         a = word[::-1]

#     else:
#         a = word[3:-3]
#         a = a[-1] + a[:-1]
# result=[]
# result.append(a)

# print(" ".join(result))
# import math
# from random import randint
# print(math.pi, randint(1, 6))
# x = 10
# def show():
#     x = 5
#     print(x)
# show()#locaal values like def is not saved in module
# print(x)

# with open('jafar.txt','w') as f:
#    f.write('learn python')
# #writes what u tell
# with open('jafar.txt') as f:
#     text=f.read()
#     print(text)
# #open the desired file
# with open('jafar.txt', 'r') as f:
#     print(f.tell())
#     print(f.read(4))
#     print(f.tell())

# #seek()changes file curser whereas tell()tells the postion
# #read(n) reads n letters

#lambda creates a small anonymous function.
# square = lambda n: n*n
# print(square(6))
# from functools import reduce
# nums = [1, 2, 3, 4]
# print(list(map(lambda x: x*2, nums)))
# #map transforms items, filter selects items, reduce combines them.
# a = [1, 2]
# b = [1, 2]
# print(a == b) # True
# print(a is b) # False
# #== compares values; is checks object identity.
# import random
# computer = random.choice(['snake', 'water', 'gun'])
# print(computer)

# import random
# import string

# message = input("Enter your message: ")
# words = message.split()

# choice = input("1. Encode\n2. Decode\nChoose: ")

# result = []

# if choice == "1":

#     for word in words:

#         if len(word) >= 3:
#             first = word[0]
#             new_word = word[1:] + first

#             prefix = ''.join(random.choices(string.ascii_letters, k=3))
#             suffix = ''.join(random.choices(string.ascii_letters, k=3))

#             new_word = prefix + new_word + suffix

#         else:
#             new_word = word[::-1]

#         result.append(new_word)

# elif choice == "2":

#     for word in words:

#         if len(word) >= 9:
#             new_word = word[3:-3]
#             new_word = new_word[-1] + new_word[:-1]

#         else:
#             new_word = word[::-1]

#         result.append(new_word)

# else:
#     print("Invalid choice!")

# if choice == "1" or choice == "2":
#     print("Result:", " ".join(result))

##file handling
## file = open("filename.txt", "mode")
## Mode	Meaning
## "r"	Read a file
## "w"	Write to a file (overwrites existing content)
## "a"	Append content at the end
## "x"	Create a new file; error if it exists
## file = open("myfile.txt", "w")

## file.write("Hello Jafar!")
## file.close()
## file = open("myfile.txt", "a")

## file.write("\nI am learning Python.")

## file.close()

## with open("myfile.txt", "r") as file:
##    content = file.read()
##    print(content)
##The file closes automatically when the with block finishes.
# import os
# for i in range(1,11):
#     name=input("enter the name :")
#     file=open("student.txt","a")
#     file.write(f"\n {name}")
#     file.close()
# with open('student.txt') as f:
#     text=f.read()
# print(text)
# import os
# if(not os.path.exists("data")):
#     os.mkdir("data")

# for i in range(0,100):
#     os.mkdir(f"data/Day{i+1}")
# import os
# for i in range(0,100):
#     os.rename(f"data/Day{i+1}",f"data/Tutorial{i+1}")
# import os
# folders=os.listdir("data")
# print(folders)
# class Employee:
#     companyname="apple"
#     noofemployee = 0
#     def __init__(self,name):
#         self.name=name
#         self.amount=0.3
#         Employee.noofemployee +=1
#     def showdetails(self):
#         print(f"the name of the Employee is {self.name} and works in {self.noofemployee} sized  {self.companyname} and amount is {self.amount}")
# emp1=Employee("jafar")
# emp1.amount=0.02
# emp1.companyname="moto"
# emp1.showdetails() 
# emp2=Employee("ali")
# # Employee.showdetails(emp1)
  
# emp2.showdetails()     


# import requests
# url="https://newsapi.org/v2/top-headlines?country=au&apiKey=f0c9f648afa1459287732710ad137dbb"
# r=requests.get(url)
# # print(r.text)
# from bs4 import BeautifulSoup
# soup=BeautifulSoup(r.text,'html.parser')
# # print(soup.prettify())
# for heading in soup.find_all("h2"):
#     print(heading.text)





















































































































