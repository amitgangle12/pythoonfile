# for i in range(1,11):
#     print(i)

# for i in range(1,10):
#     if i % 2 == 0:
#        print(i)

# list = [1,2,2,3,4,5,5,5,5]
# for i in list:
#     print(list)

# list = [10,20,30,40]
# for i in list:
#     print(i,"square of number is ",i**2)

# num = int(input("Enter a number :"))
# fact = 1
# for i in range(1,num+1):
#     fact *= i
# print(fact)

# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

# count=0
# for i in range(1991,2464):
#     if i % 2 == 0:
#         print("Number is even",i)
#         count = count + 1
# print("Total even number are - ",count)

# count = 0
# for i in range(1,4):
#     for j in range(1,4):
#         count = count + 1
#         print(count,end=" ")
#     print()

# for i in range(1,4):
#     for j in range(1,3):
#         print("*",end=" ")
#     print()

# count = 0 
# for i in range(1,6):
#     for j in range(1,i+1):
#         count = count + 1
#         print(count,end=" ")
#     print()
# 1 
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15


# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
# * 
# * *
# * * *
# * * * *
# * * * * *
# for i in range(1,6):
#     for j in range(1,6):
#         if (i == 3 or j==3):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     *     
#     *     
# * * * * * 
#     *     
#     *   

# count = 0
# for i in range(1,6):
#     for j in range(i):
#         count = count + 1
#         print(i,end=" ")
#     print()
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
# count=5
# for i in range(1,4):
#     for j in range(i):
#         print(count, end=" ")
#     count=count-1
#     print()    

# for i in range(4,6):
#     for j in range(i):
#         print(i, end=" ")
#     print()        

# def dataone():
#     str = "AMIT GANGLE"
#     vowels = "AIEOUaieou"
#     count = 0 
#     for i in str:
#         if i in vowels:
#            count = count + 1
#     print(count)
# dataone()  


# A college keeps track of student IDs in an array. IDs range from 1 to N, but one student’s ID is missing. Find the missing ID.
# Logic:

# list = [1,2,3,4,5,6,8]
# N = 8
# for i in list:
#    miss = N*(N+1)//2 - sum(list)
#    print(miss)
      
# Q2. Maximum Chocolates
# You are given an array of chocolate packets. Find the maximum chocolates in a single packet.

# choco = [20,19,30,40,50,89,98,45,57]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
# max = choco[0]
# for i in choco:
#     if i > max:
#         max = i
# print("maximum chocolate in a single packet",max)
# 
#  
# find firt element and seccound element 
# list = [1,2,3,4,5,5,6,7,8,8,96,5,33,424,345,364,46,44,]
# print("fist element",list[0])
# print("secound element",list[17])

# list = [1,2,3,4,5,5,6,7,8,8,96,5,33,424,345,364,46,44,]
# length_list = len(list)
# print(length_list)