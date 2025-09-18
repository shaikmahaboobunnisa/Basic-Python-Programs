//1. write a python program to enter your name//
name=input("enter your name")
print("your name:",name)
//2.write a p[ython program to get the input from user and print it//
num1=input("enter your first number")
num2=input("enter your second number")
print("first number:",num1)
print("second number:",num2)
//3.write a python program to print sum of two numbers//
a=int(input("enter your third  number"))
b=int(input("enter your fourth number"))
sum=a+b 
print("sum of two values:",sum)
//4.write a python program get a input from user swap 2 numbers without 3rd variable//
a=10;
b=20;
a=a+b
b=a-b
print("a:",a)
print("b:",b)
//5.write a python program get input from user swap 2 numbers with using 3 rd variable//
a=10;
b=20;
temp=a
a=b
b=temp;
print("after swapping:",a)
print("after swapping:",b)
//6.write a python program to print the primitive data types//
a=10
b=2.13
c=True
print("Integer is:",a)
print("float is :",b)
print("boolean is:",c)
//7.write a python program to print the non primitive data types//
a=(10,20,30)
b=[10 ,10,20,30]
c={10,20,20,30}
dict1={"one":1,"two":2}
print(a)
print(b)
print(c)
print(dict1)
//8.write a python program to square of a number//
a=int(input("enter the number:"))
b=a**2
print(b)
//9.write a python program to find average of 3 numbers//
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
average = (num1 + num2 + num3) / 3
print("The average of the three numbers is:", average)
//10.write a python program to check tha age group given by th user//
age=int(input("enter your age"))
if age <13:
    print("child")
elif age <= 19:
  print("Teenager")
elif age <= 59:
   print("adult")
else:
    print("invalid")
// 11.write a python program to check that username and password credentials//
username="shannu"
password=1234
user=input("enter username:")
pwd=int(input("enter password:"))
if user==username and pwd==password:
  print("login successful")
else:
   print("login failed")
//12.write a python program to develop the simple arthmatic operations//
a=float(input("enter the number"))
b=float(input("enter the number"))
operator =input("enter the operator:")
if operator=="+":
 print("result:",a+b)
elif operator=="-":
   print("result:",a-b)
elif operator=="*":
   print("result:",a*b)
elif operator=="/":
   if b!=0:
     print("result:",a/b)
else:
    print(invalid)
//13.write a python program to check the month days//
month=int(input("enter the month(1-12)"))
if (month==2):
    print("28 or 29 days")
elif month in (1,3,5,7,8,10,12):
    print("31 days")
elif month in (4,6,9,11):
    print("30 days")
else:
    print("invalid")
//14.write a python program to check the body temperature fever,normal,cold//
temperature=float(input("enter your body temperature"))
if temperature<36.0:
    print("you have cold")
elif 36.0<=temperature<=37.5:
    print("your temperture us normal")
else:
    print("you have fever")  
//15.write a python program to find print largest of 3 numbers//
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
print("The largest number is:", max(a, b, c))
//16.write a python program to enter theory marks//
theory_marks = int(input("Enter theory marks: "))
practical_marks = int(input("Enter practical marks: "))
total_marks = theory_marks + practical_marks
if theory_marks >= 35 and practical_marks >= 50 and total_marks > 60:
    print("Student passed")
else:
    print("Student failed")
//17.write a python program to check whether the number is divisible by 5 and 10//
a=int(input("enter the number"))
if(a%5==0 and a%10==0):
    print("the number is divisible by 5 and 10")
else:
     print("the number is nor divisible")
//18.write python program to check the number positive or negative//
a=int(input("enter a number"))
if(a>0):
    print("+positive")
elif(a<0):
    print("negative")
elif(a==0):
    print("zero")
//19.write a python program to convert min to sec//
a = int(input("Enter minutes: "))
sec = a * 60
print("Seconds:", sec)
//20.Write a python program to check the grade using marks//
marks = int(input("Enter your marks: "))
if marks > 80:
    grade = "A"
elif marks >= 70 and marks <= 80:
    grade = "B"
elif marks >= 50 and marks < 70:
    grade = "C"
elif marks >= 40 and marks < 50:
    grade = "D"
else:
    grade = "F (Fail)"
print("Grade =", grade)

    
