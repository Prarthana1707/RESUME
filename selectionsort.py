l=[1,2,3,4,8,6]
def selsort(l):
    n=len(l)
    for i in range(n-1):
        
        m=i
        for j in range(i+1,n):
            if l[j]<l[m]:
                m=j
        l[m],l[i]=l[i],l[m]
    return l
print(selsort(l))
                
