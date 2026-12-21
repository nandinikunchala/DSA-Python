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

#5.