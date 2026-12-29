# 1.Swap two numbers.
a=2
b=3
a,b=b,a
print(a,b)

#2.Calculate the area of a circle.
r=float(input("enter radius:"))
pi=3.14
area=pi*r*r
print(area)

#3.calculate simple intrest
P=float(input("Enter money="))
R=float(input("Enter rate of intrest="))
T=float(input("Enter time="))
SI=(P*R*T)/100
print(SI)

#4.Check wheather a number is divisible by both 5 and 11.
n=3
if n%5==0 and n%11==0:
    print("Number is divisible by both 5 and 11")
else:
    print("Not divisible by both 5 and 11")

#5.Check whether a number is even or odd.
n=int(input("Enter number:"))
if n%2==0:
    print(n,"is even")
else:
    print(n,"Not even")

#6.Check whether a number is positive,negative, or zero.
n=int(input("Enter a number"))
if n>0:
    print("Positive")
elif n<0:
    print("Negative")
else:
    print("Zero")

#7.Find the largest of three numbers.
n=[10,20,30]
max=n[0]
for x in n:
    if x>max:
        max=x
print("Largest number is",max)

#8.Check wheather a year is leap year.
year = int(input("Enter a year: "))
if year % 400 == 0:
    print("Leap Year")
elif year % 4 == 0 and year % 100 != 0:
    print("Leap Year")
else:
    print("Not a Leap Year")

#9.Create a simple calculator using if-elif.
