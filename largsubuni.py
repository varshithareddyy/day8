#longest substring with unique characters
s='aabcdabdaaecabd'
d={}
i=0
j=0
mx=0
while j<len(s):
    d[s[j]]=d.setdefault(s[j],0)+1
    while len(d)<j-i+1:
        d[s[i]]-=1
        if (d[s[i]]==0):
            d.pop(s[i])
        i+=1
    mx=max(mx,j-i+1)
    j+=1
print(mx)