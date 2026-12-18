#sub arrays with sum values
l=[5,2,2,1,0,5,2,3,5,5]
k=10
i=0
j=0
c=0
s=0
while j<len(l):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
            c+=1
            print(l[i:j])
print(c)
