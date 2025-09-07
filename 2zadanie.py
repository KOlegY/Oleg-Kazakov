from math import *
x = 16.55*10**-3
y = -2.75
z = 0.15
a = abs(x - y)
c1 = (asin(z)**2 - a)
c2 = x**(1/3)+x**(y+2)
c3 = (10*c2)**(1/2)
print(c3*c1)
4