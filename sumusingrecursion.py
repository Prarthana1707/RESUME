def sum(n):
    if n<=0:
        return 0
    
    return sum(n//10)+(n%10)
n=int(input("The vlue ofN:"))
print(sum(n))
