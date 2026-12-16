"""
s="Hello world"
print(s[0])
print(s[-1])
print(s[:7])
print(s[7:])
print(s[::-1])
print(s[::2])
print(len(s))
print(len(s)-1 )
o="world"
if o in s:
    print("yes")
else:
    print("NO")
for i in range(len(o)):
    print(s[i])

s="Hello world"
for char in s:
    print(char)
"""
s="Hello world"
print(s[2])
print(s[-2])
print(s[0:6])
print(s[0:9])
print(s[::2])
print(s[1::2])
print(s[::-1])
print(s[::-2])
print(len(s))
q="cats"
w=q.count(" ") + 1
print(w)
e=len(q)%2
n = (len(s) + 1) // 2
r = q[n:] + q[:n]
print(r)
w = s.split()
r = w[1] +" "+ w[0]
print(r)




