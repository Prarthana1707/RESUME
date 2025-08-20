def removedup(arr,n):
    temp=[0]*n
    temp[0]=arr[0]
    res=1
    for i in range(1,n):
        
        if temp[res-1]!=arr[i]:
            temp[res]=arr[i]
            res=res+1
    for i in range(res):
       
       arr[i]=temp[i]
       
    return arr[:res]


arr=[10,20,30,40,40,50]
n=len(arr)
print(removedup(arr,n))
#Time complexity:O(n),auxillary space:O(n)
