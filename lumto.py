arr=[1,2,3,4,8,6]
n=len(arr)-1
def partion(arr,l,h):
   
    p=arr[h-1]
    i=l-1
    for j in range(l,h):
        if arr[j]<p:
            i=i+1
            arr[i],arr[j]=arr[j],arr[i]
    arr[i+1],arr[h]=arr[h],arr[i+1]
    return i+1    
    
        
    
print(partion(arr,0,n))
#pivot is fixed,O(1)
