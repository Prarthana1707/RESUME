def leftrotate(arr,n):
    
    res=arr[0]
    for i in range(1,n):
        arr[i-1]=arr[i]
        
    arr[n-1]=res
       
    return arr


arr=[10,20,30,40,50]
n=len(arr)
print(leftrotate(arr,n))
#Direct method
l=[1,2,3,4,5,6]
print (l*2) 
l=l[1:]+l[0:1]
print(l)
l.append(l.pop(0))
print (l*2)        
print(arr+l)
