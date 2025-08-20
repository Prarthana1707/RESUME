lis=[1,2,3,4]
x=int(input("Enter element"))

def las(lis,x):
    low=0
    high=len(lis)-1
    while low<=high:
        mid=(low+high)//2
        if lis[mid]<x:
            low=mid+1
        elif lis[mid]>x:
            high=mid-1
        else:
            if mid==len(lis)-1 or lis[mid+1]!=lis[mid]:#if it's for 1'st occurence then it will be mid==0 or lis[mid-1]!=lis[mid]
                return  mid
    
        
    return -1
print(las(lis,x))
#O(log(n))

