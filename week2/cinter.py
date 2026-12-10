P=float(input('enter principal amount'))
R=float(input('enter rate of interest '))
T=float(input('enter time given'))
a=(P*(1+R/100)**T)
i=a-P
print(i)