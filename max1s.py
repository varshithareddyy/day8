l=[1,1,0,0,1,0,1,1,1,0,0,1,1,1,0,0,1]
i=0
k=2
m=0
c=0
s,e=0,-1
for j in range(len(l)):
    if l[j]==0:
        c+=1
    while c>k:
        if l[i]==0:
            c-=1
        i+=1
    
    if j-i+1>m:
        m=j-i+1
        s,e=i,j
    
print(l[s:e+1])     
print(m)