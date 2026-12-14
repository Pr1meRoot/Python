"""
q=0
for x in (5,6,43,):
    print(x)
    q+=x
print(q)


for i in range(21):
    print(i)


for i in range(100,110):
    print(i)


for i in range(1,50,2):
    print(i)

for i in range(10,0, -1):
    print(i)


for i in range(5):
    print("hello")



height=int(input("Сторона квадрата: "))
for rida in range(height):
    print("* "*height)





arv=int(input("arv:"))
for i in range(1,11):
    print(f"{arv}*{i}={arv*i}")



for arv1 in range(1,11):
    print(f"---{arv1}---")
    for i in range(1,11):
        print(f"{arv1}*{i}={arv1*i}")



for i in range(1,10):
    if i==5:
        break
    print(i)


x=int(input("Сторона квадрата x: "))
y=int(input("Сторона квадрата y: "))
for i in range(y):
    print("* "*x)


x=int(input("Enter the number: "))
for arv in range(1,x+1):
    print(arv,":", end="")
    for k in range (1, arv+1):
        if arv%k==0:
            print("+",end="" )
    print()

for x in range(1,26):
    print(x,":", end="")
    for q in range (1,26):
        if x%q==0:
            print(q," ",end="" )
    print()

x=int(input("Enter the Number: "))
for q in range(x+1):
        print("* "*q)

for q in range(x,0,-1):
        print("  "*(x-q)+"* "*q)

for q in range(x,0,-1):
        print("* "*q)
for q in range(1,x+1):
        print("  "*(x-q)+"* "*q)



x=int(input("Enter the number: "))
for q in range(x,0,-1):
    print(" "*(x-q)+"* "*q)
for q in range(2,x+1):
    print(" "*(x-q)+"* "*q)


x=int(input("Enter the Number: "))
y=int(input("Enter the Number: "))
for q in range(x,y+1,):
    print(q)


x=int(input("Enter the Number: "))
y=int(input("Enter the Number: "))
if y>x:
    for q in range(x,y+1,):
        print(q)
else:
    for q in range(x,y-1,-1):
        print(q)


a=int(input("Enter the Big Number: "))
b=int(input("Enter the Number: "))

i=1
e=0
if i==a%2:
    for q in range(a,b,-2):
        print(q)
elif e==a%2:
    for q in range(a-1,b-1,-2):
        print(q)

    


import random
u=0
for q in range(11):
    i=random.randint(0, 10)
    print(f"Random number is {i}")
    u=u+i
print(f"sum is {u}")



import random
u=0
o=int(input("Enter the number: "))
for q in range(o):
    i=random.randint(0, 10)
    print(f"Random number is {i}")
    u=u+i
print(f"sum is {u}")


p=0
n=int(input("Enter the number: "))
for w in range(1,n+1):
    p=p+(w**3)
    print(w)
print(p)



s=0
n=int(input("Enter the number: "))
for w in range(1,n+1):
    p=1
    for e in range(w,0,-1):
        p=p*e
    s=s+p
print(f"{s}")


n=int(input("Enter the number: "))
for p in range(1,n+1):
    for j in range(1,p+1):
        print(j, end="")
    print()
"""

for p in range(2,101):
    for w in range(2,p):
        if p%w==0:
            print(p)
        
















