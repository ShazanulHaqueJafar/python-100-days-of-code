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