arr=[1,8,6,3,9,5]
l=0
r=len(arr)-1
def merge(arr,l,r):
    
    if r>l:
        m=(r+l)//2
        merge(arr,l,m)
        merge(arr,m+1,r)
        mergesort(arr,l,m,r)
    return arr
a=[1,2]
b=[3,4,5]
def mergesort(arr,l,mid,r):
    
    
    a=arr[l:mid+1]
    b=arr[mid+1:r+1]
    n=len(a)
    m=len(b)
    k=l
    i=0
    j=0
    while i<n and j<m:
        if a[i]<=b[j]:
            arr[k]=a[i]
            k=k+1
            i=i+1
        else:
            arr[k]=b[j]
            k=k+1
            j=j+1
    while i<n:
        arr[k]=a[i]
        k=k+1
        i=i+1
    while j<m:
        
        arr[k]=b[j]
        k=k+1
        j=j+1
        
      
      
      
           
    return arr
print(merge(arr,l,r))    
    
