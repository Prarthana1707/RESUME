l=[1,2,3,4,8,6]
def insort(l):
    n=len(l)
    for i in range(n-1):
        x=l[i]
        j=i-1
        while j>=0 and x<l[i]:
            l[j+1]=l[j]
            j=j-1
        l[j+1]=x
    return l
print(insort(l))
