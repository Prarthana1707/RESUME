def power(x,n):
    res=1
    for i in range (n):
        res=res*x;
    return res
x=int(input("Enter the number:"))
n=int(input("enter n times:"))
print(power(x,n))
        
#time complexity O(n),auxilary space O(1)
