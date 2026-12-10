#basic triangle
import math
x=float(input('enter base lentgh'))
y=float(input('enter height'))
A=(0.5*x*y)
print(A)
#equilateral
print('equilateral triangle:')
a=float(input('enter side length'))
AE=(math.sqrt(3)/4)*a*a
print(AE)
#isoscles
print('isoscles triangle:')
p=float(input('enter base length'))
q=float(input('enter side length'))
AI=p/4*math.sqrt(4*q*q-p*p)
print(AI)
#right angled triangle
print('right angled triangle:')
b=float(input('enter base length'))
h=float(input('enter height'))
AR=(0.5*b*h)
print(AR)
#Herons formula
print('herons formula:')
a=float(input('enter side length a'))
b=float(input('enter side length b'))
c=float(input('enter side length c'))
s=(a+b+c)/2
As=math.sqrt(s*(s-a)*(s-b)*(s-c))
print(As)
