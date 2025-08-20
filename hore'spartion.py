arr=[8,4,7,9,3,10,5]
n=len(arr)-1
def partion(arr,l,h):
   
    p=arr[l]
    j=h+1
    i=l-1
    while True:
        i=i+1
        while arr[i]<p:
            i=i+1
        j=j-1    
        while arr[j]>p:
            j=j-1
        if i>=j:
            return arr
        arr[i],arr[j]=arr[j],arr[i]
            
    
        
    
print(partion(arr,0,n))
#pivot is not fixed,assume first element as pivot,o(n)

