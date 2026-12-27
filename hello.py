a=int(input("Mời nhập số: "))
dodai=len(str(a))
b=[]
for i in range (2,int(a**(1/2))+1):
    if a%i==0:
        b.append(i)
        b.append(a/i)
c=0
for i in range(dodai):
    c+=a%10
    a//=10  
d=0
for i in (b):
    dodai=len(str(i))
    for j in range(dodai):
        d+=i%10
        i//=10
if c==d:
    print("yes")
else:
    print("no")
