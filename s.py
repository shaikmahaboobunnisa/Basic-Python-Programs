print ('Hello World')// write a python program to enter your name//
name=input("enter your name")
print("your name:",name)
//write a p[ython program to get the input from user and print it//
num1=input("enter your first number")
num2=input("enter your second number")
print("first number:",num1)
print("second number:",num2)
//write a python program to print sum of two numbers//
a=int(input("enter your third  number"))
b=int(input("enter your fourth number"))
sum=a+b 
print("sum of two values:",sum)
//write a python program get a input from user swap 2 numbers without 3rd variable//
a=10;
b=20;
a=a+b
b=a-b
print("a:",a)
print("b:",b)
//write a python program get input from user swap 2 numbers with using 3 rd variable//
a=10;
b=20;
temp=a
a=b
b=temp;
print("after swapping:",a)
print("after swapping:",b)
//write a python program to print the primitive data types//
a=10
b=2.13
c=True
print("Integer is:",a)
print("float is :",b)
print("boolean is:",c)
//write a python program to print the non primitive data types//
a=(10,20,30)
b=[10 ,10,20,30]
c={10,20,20,30}
dict1={"one":1,"two":2}
print(a)
print(b)
print(c)
print(dict1)
//write a python program to square of a number//
a=int(input("enter the number:"))
b=a**2
print(b)
//write a python program to find average of 3 numbers//
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
average = (num1 + num2 + num3) / 3
print("The average of the three numbers is:", average)
//write a python program to check tha age group given by th user//
age=int(input("enter your age"))
if age <13:
    print("child")
elif age <= 19:
  print("Teenager")
elif age <= 59:
   print("adult")
else:
    print("invalid")

