#number of unique windows
l=[5,7,7,7,2,7,4,3]
k=3
c=0
for i in range(len(l)-k+1):
    v=0
    t=[]
    for j in range(i,i+k):
        t.append(l[j])
    for j in range(i,i+k):
        if t.count(l[j])==1:
            v+=1
    if v==3:
        c+=1
print(c)
