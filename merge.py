a=[1,2]
b=[3,4,5]
def mergesort(a,b):
    
    i=0
    k=0
    j=0
    n=len(a)
    m=len(b)
    res=[]
    while i<n and j<m:
        if a[i]<b[j]:
            res.append(a[i])
            i=i+1
        else:
            res.append(b[j])
            j=j+1
    while i<n:
        res.append(a[i])
        i=i+1
    while j<m:
        res.append(b[j])
        j=j+1
        
      
      
      
           
    return res
print(mergesort(a,b))
        
        
    
