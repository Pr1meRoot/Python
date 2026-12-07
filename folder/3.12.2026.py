"""
arv = 5
while arv<=10:
    print(arv)
    arv+=1
    if arv==5:
        break
else:
    print("stop")

arv=int(input( ))
i=1
while 1<=10:
    print(f"{arv}*{i}={arv*i}")
    i+=1

i=1
j=1
while i<=10:
    print(f"--{i}--")
    while j<=10:
        print(f"{i}*{j}={i*j}")
        j+=1
else:
    print("-"*10)

pikkus=int(input())
ridanr=0
while ridanr<pikkus:
    ridanr+=1
    print("* "*pikkus)


import random
a =random.randint(1,10)
k = 0
while k!=a:
    c+=1
    k=int(int(input())
if k<a:
          print("ff")
else:
    print("grd")
    break
print("tt")
print("jy")


x=int(input("Enter the number: "))
while x!=1 and x!=0:
    if  x%2==0 and x!=1:
        x=x//2
        print(x)
    elif x%2==1 and x!=1:
        x=((x*3)+1)//2
        print(x)
    else:
        print("i hope everything good")
else:
    print("good")


    
f=0
s=1
c=0

while c<10:
    print(f)

    n = f + s
    f = s
    s = n
    c += 1


n=int(input("number: "))
d=2
while d<n:
    if n%d==0:
        print(d)
        break
    d+=1


n=int(input("number: "))
d=n-1
while d<n:
    if n%d==0:
        print(d)
        break
    d-=1

n=int(input("Enter the number: "))
d=1
while d<=n:
    if n%d==0:
        print(d)
    d+=1


import random
import math
x=2
n=int(input("Enter the number"))
y=0
while x**y <= n:
    y+=1

print(n)
print(y-1)


y=int(input("How many km: "))
x=int(input("How many km/h: "))
a=1.1
q=1
while x <= y:
        x=x*a
        q=q+1

print(f"he did run {round(x/a, 2)} km")
print(f"for days {q-1} ")



import random
x = -1
y = 0
while x != 0:
    x=random.randint(-150,100)
    y=y+1
    print(x)

print(f"{y-1} all numbers")


import random
x = -1
y = 0
c=0
while x != 0:
    x=random.randint(0,100)
    y=y+1
    print(x)
    c = c+x

print(f"{y-1} all numbers")
print(f"{c}")


import random
x = -1
y = 0
c=0
b=0

while x != 0:
    x=random.randint(0,100)
    y=y+1
    print(x)
    c = c+x
    if x >= b:
        b = x

print(f"{y-1} all numbers")
print(f"{c}")
print(round(b, 2))
print(f"{c/y}")

import random
x = -1
y=0
t=0
while x != 0:
    x=random.randint(0,100)
    y=y+1
    if x == 100 and t == 0:
        t = y

print(f"Number 100 was {t}")

"""

import random
x = -1
y=0
t=0
b=0
while x != 0 or t < 20:
    x=random.randint(0,10)
    y=y+1
    t=t+x
    if x >= b:
        b = x

print(f"{b} and {t}")










        
        
        
        















