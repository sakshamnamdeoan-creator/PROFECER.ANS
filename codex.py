#Comments

#This is a function to print something 

# aguhchhjj
# jshhjhc
# mgrdfty
# gjjredf


#Variables 

# from math import integer
# from time import time


# pen = 12

#3 rules to writhing the variables

#1) you can't use spaces 
#2)you can't start a variable with numeric values 
#3)you should not use special characters in the variables


#The use of emp_12 = 12

#There are the 3 ways of showing the spaces 

#1) Pascal case 
# NumberOne = 1
# #2) Camel case
# numberTwo = 2
# #3) Snake case
# number_three = 3


#Data types 

#1. numbers ---> (int, float, complex) 
#int -> any value betwween -infinity to +infinity
# int() -> interger 34, 56, 78, 90, -45, -67

#float -> any value with decimal point or p/q 
#b = 57.87
#print(type(b))

#complex -> equations
# c = 2+5j
#print(type(c))

#inside variables we store data types 

#a = 34/7 (this is way of presentation of float)
#a =20j (complex of representation)

#print(type(a))


#name = 'He said "how are you doing"' (String)

#print(type(name))

#Boolean 
#Boolean --> (0,0.0,(),{},[],None,None) = False

# value = True
# value2 = False 

#paragraph = "hello i teach the world"

#INDEXTING IN STRINGS SLIcing

#Prompt is an question to the user to enter some data
#[start:stop:step]

# a = "BATTERY"
#     0123456
#a = BATTERY     

# a = "How are you "

# #print(a[-1])

# a = "AYUSHMAAN"

# print(a[0:6])
# print(a[0:6:5])


# a = "AYUSHAN"

# print(a[::2])
# #SEYAS

# print(a[::-1]) #for the reverse of the string
# print(a[::-1]) #for the forward of the string

# #TYPES CASTING AND TYPE CONVERSION

# age = "24"
# print(type(age))
# age = int(age)
# print(type(age))

# #1)int()
# #2)float() for this [ j ] j = 45.87
# #a = str(j)
# #3)str()
# #4)bool()  

# a = 12.56

# print(type(a))
# age = int(a)
# print(type(a))
# print(a)

# #bool

# a = 34.76
# b = 0
# c = 0.0
# d = "Hello"
# e = ""
# f =  None 


# # print(bool(a))
# # print(bool(b))
# # print(bool(c))
# # print(bool(d))
# # print(bool(e))
# # print(bool(f))

#  #INPUT AND OUTPUT
  
# age = 19
# name = "Ayush"

# #1st way of using variables inside a statement
# print("Hello" , name, "your age is", age)
# #2nd way of using variables inside a statement
# print(f"Hello {name} your age is {age}")


# #INPUTS

# age = input("what is your age? ")

# print(f"How are you your age is {age}? ")


#arthemathic equatation 
#These operators are used between numbers 
#(+,-,*,/,//,%,**)

# print(a + b)
# print(a -b)
# print(a * 3)


# #Basic division always give your answer in float

# print(20//5)
# #this will automatically change your data type to integer


# # (%)--> this operator will give the remainder
# print(26%5)

# #(**) this operator is used for the power calculations
# print(12**2)

# Tale inputs of 3 numbers - principal , Rate , Time 
#Calculate there simple intreast 
#Also calculate the compound intrest

# p = 1000
# r = 5
# t = 4

# p = (input("Tell your principal amount : -"))
# r =input(("Tell your rate of intrest : -"))
# t= input(("Tell your time in years : -"))

# si = (p * r * t/100)
# #SI = (P*R*T/100)

# print(f"Your simple intrest is {si} ")


# ci = (p*(1+r/100)**t)-p
# print(f"Your compound intrest is {ci} ")


#1.) Take input of two numbers and add them and print the result

# a = 10
# b = 20

# print(a + b)

#2.) Take input of two numbers and subtract them and print the result

# a = 20 
# b = 8 

# print(a - b)

#3.) Take input of two numbers and multiply them and print the result

# a = 5
# b = 6

# print(a * b)

#4.) Take input of two numbers and divide them and print the result

# a = 20
# b = 4

# print (a / b)

#5.) Take input of a prize and quantity and calculate the average marks

# a = 70
# b = 80
# c = 90

# average = (a + b + c) / 3
# print(f"Your average marks is {average} ")
#answer = 80.0

#6.) Take input of a number and find its square and cube and print the result

a = 5

# print(5**2) # 25
# print(5**3) # 125

#7.) Take input of a prize and quantity and calculate the total cost and print the result

# Prize = 50
# Quantity = 3

# print(Prize * Quantity)
# total_cost = Prize * Quantity
# print(f"Your total cost is {total_cost} ")

# answer = 150

#8.)Take input of total minutes and convert it into hours and minutes and print the result

# total_minutes = 135
# hours = total_minutes // 60 #(floor division)
# minutes = total_minutes % 60
# print(f"{total_minutes} minutes is equal to {hours} hours and {minutes} minutes.")

# answer = 2 hours and 15 minutes

#9.) Take the input of a number and remainder when divided by 5 and print the result

# a = 17

# print(a % 5)
# answer = 2 

#10.) Take the input of the two numbers and calculate the first number raised to the power of the second number and print the result

# a = 2
# b = 3

# print(a ** b)
# answer = 8

# Assignment operators
# Short hand operators
#(+= , -= , *= , /= , //= , %= , **= )
#(add and assign , subtract and assign , multiply and assign , divide and assign , floor division and assign , modulus and assign , exponentiation and assign )

# a = 20
# a += 10
# print(a) #30

# a = 20
# a -= 10
# print(a) #10

# a = 20
# a *= 5
# print(a) #100

# a = 20
# a /= 4
# print(a) #5.0

# a = 20
# a //= 3
# print(a) #6

# a = 20
# a %= 3
# print(a) #2

# a = 2
# a **= 3
# print(a) #8
 

#Comaprision operators
#comparision operators results will always be in [BOOLEAN]
#( == . != , < , > , <= , >= )
#(equal to , not equal to , less than , greater than , less than or equal to , greater than or equal to )


# print(12 == 12) #True
# print(12 != 12) #False
# print(12.1 < 12) #False
# print(13 > 12) #True
# print(12 >= 11) #True
# print(12 <= 12.1) #True


# LOGICAL OPERRATORS
# ( and , or , not )

#1.)[AND]--> returns TRUE if both the conditions are TRUE otherwise it will return FALSE
#2.)[OR]--> returns TRUE if even a single condition is TRUE otherwise it will return FALSE
#3.)[NOT]--> reverse the boolean value of the condition if it is TRUE then it will return FALSE and if it is FALSE then it will return TRUE


# [ AND OPERATORS ]---> alcomaparision must be TRUE, then only the result will be true 
# If even a single comparioson is FALSE whose result will be FALSE


# a = 10
# b = 20
# c = 30
# d = 5
# print(c > b) and (c > a) and (c > d)


# [ OR OPERATOR ]---> out of all comaprision if even a single comparision is TRUE then the wholeee result well be TRUE 

# print(12 != 12 or 34 > 56 or 78 != 78 , 34 > 78)

# # [ NOT OPERATORS]---> this operators converts TRUE and FALSE and FALSE to TRUE 

# print(not 12 == 12)

# print((not 12 != 45 or 12 ==34 or not bool(0))) or ((23 == 23 and 45 != 34 and 34 > 89))


#1.) Take input of two numbers and check whether both numbers are not equal
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# print(a != b)

# a = 10
# b = 15 
# print(a != b) #True

#2.) Take a number as a input and add 10 to it using an assignment operaator and print the result
# a = int(input("Enter a number: "))

# a = 25 
# a += 10
# print(a) #35

#3.) Take a number as input and subtract 5 from it using an assignment operators

# a = 30
# a -= 5
# print(a) #25

#4.) Take input of two numbers and check whether the first number is greater than or equal to the second number


# a =20
# b =20

# a >= b
# print(a >= b) #True


# Flow statement 

# IF ELSE

# age = int(input("Tell your age :-"))
# if age >= 18:
#     print("yes you can vote")
# else:
#     print("no you cannot vote")

#     # Take 2 inputs a and b and find the greater number

#     a = int(input("tell your first number :-"))
# #     b = int (input("tell your secound numbers"))
# if a > b:   
#     print(f"{a} is greater than {b}")
# elif b > a:
#     print(f"{b} is greater then {a}")
# else:
#     print("both the numbers are equal")

# #10---> KURKURA
#20---> ICE CREAM
#100--> MOMOS
#500--> PARTY

# money = int(input("tell the note value :-"))

# if  money == 10:
#     print ("you can buy kurkura")
# elif money == 20:
#     print ("you can buy ice cream")
# elif money == 100:
#     print ("you can buy momos")
# elif money == 500:
#     print ("you can buy party")


#QUESTION PRACTICE 

#1.) Take 3 int input from user and check and print the result all are equal any of two are equal and no number are equal 

# a = int(input("Tell you first number :-"))
# b = int(input("Tell you first secound :-"))
# c = int(input("Tell you first third :-"))

# if a == b and b == c:
#    print("all the numbers are equal ")
# elif a == b or b == c or c == a:
#     print("any two numbers are equal ")
# else:
#     print("print no numbers are equal")

#2.) Accepcet the gender from the user as char and print thr rescetive greeting message 
#ex - good moring sir ( choose the gender)

# gen = input("what is your gender (M or F) :-  ")

# if gen == "M":
#     print("good moring sir")
# else:
#     print("good moring ma,am")

# if gen =="M":
#      print("good moring !")
# elif gen == "F" or gen == "f":
#       print(" goodmoring ma,am !")
# else:
#      print("good moring LBTB !")


# num = int(input("Tell your number:- "))
# if num % 2 == 0: 
#    print("even number")
# else:
#     print("odd number")

#Accept a year and check if it a leap year or not (google to find out what's a leap year)

# year = int(input("tell your yearn:-"))

# if (year %100 == 0 and year %4 == 0) or year %400 == 0:
#     print("leap year ")
# else:
#     print("not a leap year ")

# #Take 3 int inputs from user and check and print the result all are equal any of two are equal no numbers are equal( use and or )

# a = int(input("Tell your first number :-"))
# b = int(input("Tell your secound number :-"))
# c = int(input("Tell your third number :-"))

# if a == b and b == c:
#     print("all the numbers are equal")
# elif a == b or b == c or c == a:
#     print("any of two are equal")
# else:
#     print("no numbers are equal")   

# #Accept two numbers and print the greatest between them

# a = int(input("enter the first number:-"))
# b = int(input("enter the secound number:-"))

# if a > b:
#     print(f"{a} is greater than {b}")
# else:
#     print(f"{b} is greater than {a}")

# #Accept the gender from the user as char and print the respective greeting message Ex - Good Morning Sir (on the basis of gender)

# gen = (input("what is your gender (M or F)"))

# if gen == "M":
#     print("good moring sir")
# else:
#     print("good moring ma,am")

# # Accepty the gender and handle the wrong !

# gen = input("what is your gender (M or F) :-")

# if gen == "M" or gen == "m":
#      print("good moring sir")
# elif gen == "F" or gen == "f":
#      print("good moring ma,am")
# else:
#      print("not prefer to say")

# # check wheather an alphabet is vowel or consonant (use and or)

# ch = input("Enter an alphabet: ")

# if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
#     print(f"{ch} is a vowel.")
# else:
#     print(f"{ch} is a consonant.")

# year = int(input("enter you year"))

# if year % 4 == 0:
#     print("leap year")
# elif year % 100 == 0:
#     print("not a leap year")
# else: 
#     print("None")


# # #2
# # if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
# #     print("print leap")
# # else:
# #     print("not a leap yaer")


# hour = int(input("enter hours (0-23)"))

# if hour < 0 or hour > 23:
#   print("invaild hours")
# elif hour >= 5 and hour <= 11:
#     print("good moring")
# elif hour >= 12 and hour <= 16:
#     print("good afternoon")
# elif hour >= 13 and hour <= 20:
#     print("good evening")
# else:
#     print("good night")


# # largest number of three numbers 
# #take three numbers from the user and print the largest one without using max(. if all three are the equal.)

# # test with
# # 10 5 3
# # 3 10 5
# # 3 5 10 
# # 5 5 3 
# # 5 5 5

# import builtins

# a = int(builtins.input("enter your first number"))
# b = int(builtins.input("enter your secound number"))
# c = int(builtins.input("enter your third number"))

# if a == b and a == c:
#     print("all the three are the equal")
# elif a >= b and a >= c:
#     print("a is greatest")
# elif b >= a and b >= c:
#     print("b is greatest")
# else:
#     print("c is greatest")

# num = int(input("please tell your number :-"))
# if num %2 == 0:
#     print("even number")
# else:
#     print("odd number")

# num =  int(input("enter the number :-"))

# if num > 0:
#     print("positive number")
# elif num < 0:
#     print("negative number")
# else:
#     print("zero")

# num = int(input("enter the number :-"))

# if num %2 == 0:
#     print("even number")
# else:
#     print("odd number")

# score = int(input("enter the score :-"))

# if score >= 40:
#     print("PASS")
# else:
#     print("FAIL")

# first = int(input("enter the first number :- ")) #int/float
# second = int(input("enter the second number :- "))

# if first > second:
#     print("the largest number is", first)
# elif second > first:
#     print("the largest number is", second)
# else:
#     print("both numbers are equal")


# age = int(input("tell the age :-"))

# if age < 13:
#     print("child")
# elif age <= 19:
#     print("teenager")
# else:
#     print("adult") 

# num = int(input("enterthe number :-"))

# if num >= 10 and num <= 50:
#     print("in a range")
# else:
#     print("out of range")


# day = input("enter the name of the day :-")

# if day == "SATURDAY" or day == "SUNDAY":
#     print("weekend")
# else:
#     print("weekday")

# username = input("enter your username :-")
# password = input("enter your password :-")

# if username == "ayush_namdeo" and password == "python12345":
#     print("login successful")
# else:
#     print("login failed")

height = float(input("tell me your height in cm :-"))
age = int(input(" enter your age :-"))

if height >= 140 and age >= 12:
    print("you can ride the roller coaster")
else:
    print("you cant ride the roller coaster")