import random
x=[]
n = int(input("enter n: "))
p=[]
for t  in range (n):
    m=random.randint(1,9)
    s=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    #r=random.sample(s,n)
    r = "".join(random.sample(s, n))
    p.append(r)
    p.append(str(m))
    f=random.sample(p,n)

u=""
for value in f:
    u+=value
    
c="www."
g=".com"
d=c+u+g
x.append(d)

for w in range (n):
    y=[] 
    for b in range (n):
        j=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        L=random.randint(1,9)
        #z=random.sample(j,n)
        z = "".join(random.sample(j, n))
        y.append(str(L))
        y.append(z)
        e=random.sample(y,n)
        
u2=""
for value2 in e:
    u2+=value2
    
o=u2+"@"+u+g
x.append(o)
    
print(x)    
    
    
    
    
    