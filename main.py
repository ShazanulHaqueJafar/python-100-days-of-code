# print("jafar")
# doouble=lambda x:x*2
# print(doouble(5))
# def appl(fx,value):
#     return 6+fx(value)
# print(appl(lambda x:x*x*x,2))
# def multipy(x,y):
#     return x*y
# print(multipy(2,3))


##map,filter,reduce
# def cube(x):
#     return x*x*x
# # print(cube(2))

# l=[1,2,3,4,6,3]
# # newl=[]
# # for item in l:
# #     newl.append(cube(item))
# # print(newl)

# newl=list(map(cube,l))
# print(newl)

#filter 
# l=[1,2,3,5,6]
# def filter_function(a):
#     return a>2
# neweewl =list(filter(filter_function,l))
# print(neweewl)

# newll=list(map(lambda  x:x*x*x,l))
# print(newll)
# from functools import reduce
# average=lambda x,y:(x+y)/2
# print(average(2,3))
# list=[1,2,4,6,8]
# sum=reduce(lambda x,y:x+y,list)
# print(sum)
# avg=reduce(lambda x,y:(x+y)/2,list)
# print(avg)
# def mysum(x,y):
#     return x+y
##reduce:(x+(y+(z+w)))
# t=reduce(mysum,list)
# print(t)
# def av(x,y):
#     return (x+y)/2
# o=reduce(av,list)
# print(o)
##fibonacci series
# a,b=0,1
# while a<1000:
#     print(a,end=',')
#     a,b=b,a+b
##'==' operators
# a="hello"
# b=" hello"
# print(a==b)# matches value
# print(a is b)#matches exact location
# a=5
# b="5"
# print(a==b)
# print(a is b)
# c=5
# d= 5
# print(c==d)
# print(c is d)
# a=[1,3,5]
# b=[1,3,5]
# print(a is b)
# print(a==b)
# c=[1,2,3]
# d=[2,1,3]
# print(c==d)
# print(c is d)
# print('SNAKE WATER GUN GAME' \
# 'The rules are:'\
# '1.if snake and gun:gun wins' \
# '2.if water and snake :snake wins' \
# '3.if water and gun :water wins' \
# 'snake:0,water :1,gun:2'
# )
# t=int(input("enter no of trials:"))
# score=0
# for i in range(t):
#     import random
#     a=random.randint(1,3)
#     print("computer value is : ",a)
#     b=int(input("Enter a no.from 1 to 3 : "))
#     if a==b:
#         print("draw")
#     elif a>b and (a+b)%2==1:
#         print("win")
#         score +=1
#     elif a<b and (a+b)%2==0:
#         print("win")
#         score +=1
#     elif b<1 or b >3 :
#         print("Invalid input,loss")
#         score -=1
#     else:
#         print("loss")
#         score -=1
    
# print("your total score is:",score,"out of",t)


##OOPS

# class person():
#     name="jafar"
#     age=19
#     occupation="student"
#     def info(self):
#         print(f"{self.name} is a {self.occupation}")
# a=person()
# print(a.name,"is a",a.occupation) 
# a.name="ali"
# a.occupation="teacher"
# a.info()
# b=person()
# b.name="maryam"
# b.occupation="employee"
# b.info()

##constructor

# class person:
#     def __init__(self,n,o):
#         print("Hey,I am a person")
#         self.name=n
#         self.occ=o

#     def info(self):
#         print(f"{self.name} is a {self.occ}")


# a=person("jafar","student")
# b=person("ali","teacher")
# a.info()
# b.info()

##decorater :it is useed to add a given statement in all the messages


# def greet(fx):
#     def mfx(*args,**kwargs):
#         print("good morning ")
#         fx(*args,**kwargs)
#         print("thanks for using this function")
#     return mfx

# @greet 
# def hello():
#     print("hello world")

# hello()
#  ##or 
# greet(hello())
# @greet
# def add(a,b):
#     print(a+b)
# add(1,2)
# ##or 
# greet(add(2,3))

##setter
# class MyClass:
#     def __init__(self,value):
#         self._value=value
#     def show(self):
#         print(f"value  is {self._value}")
#     @property
#     def value(self):
#         return self._value

# obj=MyClass(10)
# obj.show()

##innheritencee
# class Employee:
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id
#     def showDetails(self):
#         print(f"The name of Employee : {self.id} is {self.name}")
# class programmer(Employee):
#     def showLanguage(self):
#         print("the default language is python")
# e1=Employee("Rohan Das", 400)
# e1.showDetails()
# e2=Employee("harry",4100)
# e2.showDetails()
# e2=programmer("harry",4100)
# e2.showLanguage()

##PRACTICE SESSIOSN
# class Employee:
#     def __init__(self, name, id, no):
#         self.name = name
#         self.id = id
#         self.no = no

#     def showDetails(self):
#         print(f"The name of Employee : {self.id} and {self.no} is {self.name}")
# e1 = Employee("shazan", 48, 82712)
# e1.showDetails()

# class details(Employee):
#     def showdata(Employee):
#         print("how are u")

# e1=details("shazan",48,82712)
# e1.showdata()
##access modifiers
##public
# class Employee:
#     def __init__(self):
#      self.name="jafar"
# a=Employee()
# print(a.name)
##private 
# class Student:
#    def __init__(self):
#       self.__name="ali"
# b=Student()
# print(b.__name)
##now to get access
##name mangling method:to protect class private to accedentially ..
# class Friends:
#    def __init__(self):
#       self.__name = "tom"
# c=Friends()
# print(c._Friends__name)
# print(c.__dir__())
# class MyClass:
#     def __init__(self):
#         self._private_attribute="i am a private attribute"
#         self.__mangled_attribute="i am a mangled attribute"
# my_object=MyClass()
# print(my_object._private_attribute)
# ##print(my_object.__mangled_attribute) ,shows an atrubute error
# print(my_object._MyClass__mangled_attribute)
# class Library:
#       noOfbooks= 0
    
#       def __init__(self,name):
#             self.name=name
#             Library.noOfbooks +=1
#       def showdetails(self):
#             print(f"book with serial no {self.noOfbooks} is {self.name}")
# book1=Library("one piece")
# book1.showdetails()
# book2=Library("death note")
# book2.showdetails()


##static methods

# class Math:
#     def __init__(self,num):
#         self.num=num

#     def addtonum(self,n):
#         self.num = self.num+ n
#     @staticmethod
#     def add(a,b):
#         return a+b
# a=Math(5)
# print(a.num)
# a.addtonum(6)
# print(a.num)
# print(a.add(7,2))
# print(Math.add(4,5))

##instance variable vs class variable
## class:make group to put on details about it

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
# 
#     
# class Myclass:
#     class_variable = 0

#     def __init__(self):
#         Myclass.class_variable += 1
#     def t(self):
#         print(self.class_variable)
##you get output 1,2
# obj1=Myclass()
# obj1.t()
# obj2=Myclass()
# obj2.t()

## but if you write like:(you get output 2)
# obj1=Myclass()
# obj2=Myclass()
# obj1.t()
# obj2.t()


##library management

# class Library:
#     def __init__(self):
#         self.nobooks= 0
#         self.books = []
#     def addbooks(self,book):
#         self.books.append(book)
#         self.nobooks= len(self.books)
#     def showInfo(self):
#         print(f"the library has {self.nobooks} books.The books are")
#         for book in self.books:
#             print(book)
# l1=Library()
# l1.addbooks("harry poteer")
# l1.addbooks("spiderman")
# l1.showInfo()

# a=[1,2,3,4]
# b=len(a)
# print(b)


##task is to rename the files in the folder
##path=r"location of folder"
##os.chdir(path)--changes current locatiion to folder selected 
##os.listdir()--tells what files are inside it

# os.getcwd()--tells the path of the current folder  
# import os
# path=r"C:\Users\shaza\OneDrive\Pictures\Saved Pictures"
# os.chdir(path)
# l=os.listdir()
# count=1
# for image in l:
#     if image.endswith((".PNG")):
#         extension=os.path.splitext(image)[1]
#         new_name=f"{count}{extension}"
#         os.rename(image,new_name)
#         count += 1
# print("all images renamed successfully")
# for i,photos in enumerate(l,start=1):
#     l[i-1]=f"{i}.png"
# print(l)
# print(os.getcwd())
# print(os.listdir())  

##class method
# class Employee:
#     company="apple"
#     def show(self):
#         print(f"the name of the employee is{self.name} and works in {self.company}")
#     @classmethod
#     def changecompany(cls,newcompany):
#         cls.company=newcompany
# e1=Employee()
# e1.name="jafar"
# e1.show()
# e1.changecompany("tesla")
# e1.show()
# print(Employee.company)
##the company apple is class and doesn't change for an instance ,to complete change it we use @classmethod .

##class as constructors
# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary

# e1=Employee('jafar',1200)
# print(e1.name)
# string="harry-120000"
# b=string.split("-")
# print(b)
##join-makes list into sentence,
##split-makes sentence into list
#append-add elements in list
# e2=Employee(string.split("-")[0],string.split("-")[1])
# print(e2.name)
# ##to make our programm look neat ,
# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary

#     @classmethod
#     def fromStr(cls,string):
#         return cls(string.split("-")[0],string.split("-")[1])
# string="john-1300"
# e2=Employee.fromStr(string)
# print(e2.name)


# from datetime import date, time, datetime
# now = datetime.now()             # current local date & time   
# print(now)

# d = date(2026, 12, 16)           # date only
# t = time(14, 30, 0)              # time only
# dt = datetime(2026, 12, 16, 14, 30)  # combined

# x=(1,2,3)
# print(dir(x))
# print(x.__len__)
##dir()tells the methods which can  be applied on a list or tuple
# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         self.version=1
# p=Person("john",30)
# print(p.__dict__)
##dict()tells about the elements in the self operator
# print(help(Person))
##help()helps to knnow all about the class
# class Shape:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def area(self):
#         return self.x * self.y
# rec=Shape(3,5)
# print(rec.area())

# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
#         super().__init__(radius,radius)

#     def area(self):
#         return 3.14*super().area()
# circle=Circle(3)
# print(circle.area())

##operator overloaading
# class Vector:
#     def __init__(self,i,j,k):
#         self.i=i
#         self.j=j
#         self.k=k
#     def __str__(self):
#         return f"{self.i}i+{self.j}j+{self.k}k"
#     def __add__(self,x):
#         return Vector(self.i+x.i,self.j+x.j,self.k+x.k) 
    
# v1=Vector(3,5,6)
# v2=Vector(1,2,9)
# print(v1+v2)
# print(type(v1+v1))

##single inheritence:it contains the properties if the parent class
# class Animal:
#     def __init__(self,breed,sound):
#         self.breed=breed
#         self.sound=sound
#     def makes_sounds(self):
#         print("sound made by animals")
# class cats(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self,breed, sound):
#         self.name=name
#     def makes_sounds(self):
#         print("barks!")
# d=cats(kitten,cat)    

# class Employee:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"the name of the Employee is{self.name}")

# class Dance:
#     def __init__(self,dance):
#         self.dance=dance
#     def show(self):
#         print(f"the dance is{self.dance}")
# class DancerEmployee(Dance,Employee):#first dance then employee
#     def __init__(self, name,dance):
#         self.name=name
#         self.dance=dance

# o= DancerEmployee("jaf","kath")
# o.show()
# print(DancerEmployee.mro())#it tells which function runs first

##multilevel inheritence
# class Animal:
#     def __init__(self,name,species):
#         self.name=name
#         self.species=species

#     def show_details(self):
#         print(f"Name:{self.name}")
#         print(f"Species:{self.species}")

# class Dog(Animal):
#     def __init__(self,name,breed):
#         Animal.__init__(self,name,species="dog")
#         self.breed=breed

#     def show_details(self):
#        Animal.show_details(self)
#        print(f"Breed:{self.breed}")

# class GoldenRetriever(Dog):
#     def __init__(self,name,color):
#         Dog.__init__(self,name,breed="GoldenRetriever")
#         self.color=color

#     def show_details(self):
#         Dog.show_details(self)
#         print(f"color:{self.color}")

# o=GoldenRetriever("tommy","black")

# o.show_details()
# print(GoldenRetriever.mro())

#hybrid class

# class BaseClass:
#     pass
# class Derived1(BaseClass):
#     pass
# class Derived2(BaseClass):
#     pass
# class Derived3(Derived1,Derived2):
#     pass


# #hierarchial class

# class BaseClass:
#     pass
# class D1(BaseClass):
#     pass
# class D2(BaseClass):
#     pass
# class D3(D1):
#     pass


##use API to do give shoutout to the person in list.
##pip install pywin32
# import win32com.client
# l=["jafar","ali","usman","umar","osama"]
# speaker = win32com.client.Dispatch("SAPI.SpVoice")
# speaker.Rate = -1          # speaking speed
# speaker.Volume = 100      # loudness
# for word in l:
#     speaker.Speak(f"shoutout to {word}")   

# import time
# def usingfor():
#     for i in range(5000):
#         print(i)
# def usingwhile():
#     i=0
#     while i<5000:
#         i=i+1
#         print(i)

# init=time.time()
# usingfor()
# t1=time.time()-init
# init=time.time()
# usingwhile()
# t2=time.time()-init
# print(t2)
# print(t1)

# import time
# print(4)
# time.sleep(3)#runs program after 3 sec
# print("jafar")

# import time
# t=time.localtime()
# formatted_time=time.strftime("%Y-%m-%d %H:%M:%S",t)
# print(formatted_time)


##command line utility
# import argparse
# import sys

# def calc(args):
#     if args.o=='add':
#         return args.x+args.y
#     elif args.o=='mul':
#             return args.x*args.y
#     elif args.o=='sub':
#             return args.x-args.y
#     elif args.o=='div':
#             return args.x/args.y
#     else:
#           return "something went wrong"
# if __name__ == '__main__' :
#     parser = argparse.ArgumentParser()

#     parser.add_argument('--x', type=float, default=0.0)
#     parser.add_argument('--y', type=float, default=0.0)
#     parser.add_argument('--o', type=str, default='add')

#     args = parser.parse_args()

#     print(calc(args))
##to run this go to powershell and type:
## cd "C:\Users\shaza\OneDrive\Desktop\Python"
## python .\main.py --x 7 --y 8 --o add
##  python .\main.py --x 7 --y 8 --o mul



##walrus operator("" := "")

# a=True
# print(a:=False)
# l=[1,2,3,4,5]
# while (n:=len(l))>0:
#     print(l.pop())
# for i in range(5):
#     names=["jafar","saif","ali"]
#     if(name:= input("enter a name:")) in names:
#         print(f"Hello, {name}!")
#     else:
#          print("Name not found!")

# foods=list()
# while (food := input("what food do you like?")) !="quit":
#     foods.append(food)
# print(foods)

##shutil
# import shutil
# import os
# shutil.copy("main.py","main2.py")#it copies the exact file name with main2.py
# shutil.copttree("folder1","myfolder")#it copies a folder 
# shutil.move("folder1/main.py","main.py")#moves a file from one locatio to other
# shutil.rmtree("myfolder")#to remove a given folder 
# os.remove("main2.py")#to remove a file

##request module
# import requests
# url="https://www.codewithharry.com/blogpost/django-cheatsheet"
# r=requests.get(url)
# # print(r.text)
# from bs4 import BeautifulSoup
# soup=BeautifulSoup(r.text,'html.parser')
# # print(soup.prettify())
# for heading in soup.find_all("h2"):
#     print(heading.text)


##exercise  NEWSAPI
# import requests
# u="https://newsapi.org/v2/top-headlines?country=au&apiKey=f0c9f648afa1459287732710ad137dbb"
# r=requests.get(u)
# from bs4 import BeautifulSoup
# s=BeautifulSoup(r.text,'html.parser')
# for heading in s.find_all("h2"):
#     print(heading.text)


# import requests
# url="https://newsapi.org/v2/top-headlines?country=au&apiKey=f0c9f648afa1459287732710ad137dbb"
# r=requests.get(url)
# # print(r.text)
# from bs4 import BeautifulSoup
# soup=BeautifulSoup(r.text,'html.parser')
# # print(soup.prettify())
# for heading in soup.find_all("h2"):
#     print(heading.text)



# import requests
# import datetime

# apiKey = None
# date_to = None
# #apiKey can be hardcoded here for continuous use.

# query = str(input("What would you like to know the news on? : "))
# if apiKey == None:
#     apiKey = str(input("Please enter your API Key here : "))
# Top = str(input("How many articles would you like to see? Leave empty to see the top 5 : "))
# date_from = str(input("Please enter the date you would like to see the results from or leave empty to see the latest results : "))
# if date_from:
#     date_to = str(input("Please enter the date upto which you would like to see the results for or leave empty to include the latest results : "))
#     if not date_to:
#         date_to = str(datetime.date.today())
# else:
#     date_from = datetime.date.today() - datetime.timedelta(days=1)
# if not apiKey or not query:
#     print("Please enter everything that is requested.")
#     exit()
# if not Top:
#     Top = 5
# else:
#     try:
#         Top = int(Top)
#     except Exception as e:
#         print(e)
#         exit()
# url = f"https://newsapi.org/v2/everything?q={query}&from={date_from}&to={date_to or datetime.date.today()}&sortBy=popularity&apiKey={apiKey}&language=en"
# try:
#     response = requests.get(url)
#     response.raise_for_status()
# except Exception as e:
#     print(e)
# raw_dictionary = response.json()
# print("status:", raw_dictionary["status"])
# print("Total Results Found:", raw_dictionary["totalResults"])
# for number, article in enumerate(raw_dictionary["articles"][:Top], 1):
#     print(f"{number}. Source:",article["source"]["name"] or "Unknown")
#     print("Author:", article["author"] or "Unknown")
#     print("Title:", article["title"])
#     print("Description:", article["description"] or "No Description Available.")


##generators(it helps to generate value on the fly)
# def my_generators():
#     for i in range(50000):
#         yield i
# gen=my_generators()
# for j in gen:
#     print(j)


##function catching in python(it helps to memoize the data so taht it can be used without computation)
# from functools import lru_cache
# import time

# @lru_cache(maxsize=None)
# def fx(n):
#     time.sleep(5)
#     return n*5

# print(fx(20))
# print("done for 20")
# print(fx(10))
# print("done for 10")
# print(fx(20))
# print("done for 30")
# print(fx(20))
# print("done for 20")
# print(fx(20))
# print("done for 10")
# print(fx(60))
# print("done for 60")

# import requests
# import json
# query=input("what type of news are you interested in it: ?")
# url="https://newsapi.org/v2/everything?q={query}&from=2026-11-18&sortBy=publishedAt&apiKey=f0c9f648afa1459287732710ad137dbb"
# r=requests.get(url)
# news=json.loads(r.text)
# # print(news,type(news))
# for article in news["articles"]:
#     print(article["title"])
#     print(article["description"])
#     print("-------------------------------------")

##to explore more go to news.api,,,documentation (customisation)or (everything)

##drink water reminding app

##regular expression
# import re

# pattern="bowl"
# text='''Cricket is a bat-and-ball game that is played between two teams of eleven players on a field, at the centre of which is a 22-yard (20-metre; 66-foot) pitch with a wicket at each end, each comprising two bails,Wricket,Tricket,Mricket (small sticks) balanced on three stumps. Two players from the batting team, the striker and nonstriker, stand in front of either wicket holding bats, while one player from the fielding team, the bowler, bowls the ball toward the striker's wicket from the opposite end of the pitch. The striker's goal is to hit the bowled ball with the bat and then switch places with the nonstriker, with the batting team scoring one run for each of these swaps. Runs are also scored when the ball reaches the boundary of the field or when the ball is bowled illegally.'''
# match=re.search(pattern,text)
# print(match)
##re.search tells whether there is 'pattern' in the 'text' provided,and stops after first match

# p=r"[A-Z]+ricket"
# t='''Cricket is a bat-and-ball game that is played between two teams of eleven players on a field, at the centre of which is a 22-yard (20-metre; 66-foot) pitch with a wicket at each end, each comprising two bails,Wricket,Tricket,Mricket (small sticks) balanced on three stumps. Two players from the batting team, the striker and nonstriker, stand in front of either wicket holding bats, while one player from the fielding team, the bowler, bowls the ball toward the striker's wicket from the opposite end of the pitch. The striker's goal is to hit the bowled ball with the bat and then switch places with the nonstriker, with the batting team scoring one run for each of these swaps. Runs are also scored when the ball reaches the boundary of the field or when the ball is bowled illegally.'''
# m=re.finditer(p,t)
# for match in m:
#     print(match.span())
#     print(match)
#its type is tuple


##asyncio:helps to work 2 to 3 functions together
# import time
# import asyncio
# import requests

# async def function1():
#     URL = "https://instagram.com/favicon.ico"
#     response = requests.get(URL)
#     open("instagram. ico", "wb").write(response.content)
#     print("func 1")


# async def function2():
#     URL = "https://instagram2.com/favicon.ico"
#     response = requests.get(URL)
#     open("instagram. ico", "wb").write(response.content)
#     print("func 2")

# async def function3():
#     URL = "https://instagram3.com/favicon.ico"
#     response = requests.get(URL)
#     open("instagram. ico", "wb").write(response.content)
#     print("func 3")

# async def main():
#     L=await asyncio.gather(
#         function1(),
#         function2(),
#         function3(),
#     )

#     print(L)


##multithreading:run multiple function simutaneously
# import threading
# import time
# from concurrent.futures import ThreadPoolExecutor
# def fun(seconds):
#     print(f"Sleeping for {seconds} seconds")
#     time.sleep(seconds)

# time1=time.perf_counter()
# #normal code
# fun(4)
# fun(2)
# fun(1)
# time2=time.perf_counter()
# print(time2-time1)


# #code using threads
# time3=time.perf_counter()
# t1=threading.Thread(target=fun,args=[4])
# t2=threading.Thread(target=fun,args=[2])
# t3=threading.Thread(target=fun,args=[1])
# t1.start()
# t3.start()
# t2.start()
# time4=time.perf_counter()
# print(time4-time3)

# def poolingDemo():
#     with ThreadPoolExecutor() as executor:
#         future1 = executor.submit(fun, 3)
#         future2 = executor.submit(fun, 2)
#         future3 = executor.submit(fun, 4)
#         print(future1.result())
#         print(future2.result())
#         print(future3.result())
#         l = [3, 5, 1, 2]
#         results = executor.map(fun, l)
#         for result in results:
#           print(result)

# poolingDemo()

##multiprocessing:download random pic from online 

# import multiprocessing
# import requests
# import os
# if not os.path.exists("files"):
#     os.mkdir("files")
# else:
#     pass
# def downloadfile(url,name):
#     response =requests.get(url)
#     open(f"files/file{name}.jpg","wb").write(response.content)


# url="https://picsum.photos/2000/3000"
# for i in range(5):
#     downloadfile(url,i)

# import concurrent.futures
# import requests
# def downloadfile(url,name):
#     response =requests.get(url)
#     open(f"files/file{name}.jpg","wb").write(response.content)
# url="https://picsum.photos/2000/3000"
# with concurrent.futures.ProcessPoolExecutor( ) as executor:
#     l1 = [url for i in range(5)]
#     l2 = [i for i in range(5)]
#     results = executor.map(downloadfile, l1, l2)
#     for r in results:
#         print(r)


##water drinking reminder
# import time
# from plyer import notification

# time_hour=float(input("set the hours after you want to drink water: "))
# while(True):
#     time.sleep(time_hour + 3600)
#     notification.notify(title="water",
#                         message="you should drink water",
#                         timeout=60)


# for i in range(1,6):
#     print("*"*i)












































