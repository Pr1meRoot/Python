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

"""

a=int(input("Enter the Number: "))
b=int(input("Enter the Number: "))
for q in range(a,b,)
    print(




















