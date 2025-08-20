n=int(input("Enter the number:"))
   
if n==1:
    print("NO Prime numbers")
isprime=[True]*(n+1)
i=2
while(i<=n):
    if isprime[i]:
        for j in range(i*i,n+1,i):
             isprime[j]=False
    i=i+1


for i in range(2,n+1):
    if isprime[i]:
        print(i) 
#time complexity:O(nloglogn)
