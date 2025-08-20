def power(x,n):
    if n==0:
        return 1
    temp=power(x,n/2)
    temp=temp*temp
    if n%2==0:
        return temp
    else:
        return temp*x
    
x=int(input("Enter the number:"))
n=int(input("enter n times:"))
print(power(x,n))
        
#time complexity:O(logn)/auxillary space:O(logn)
