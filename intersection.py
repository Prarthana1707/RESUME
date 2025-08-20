a=[1,2]
b=[2,3,4,5]
i=0
k=0
j=0
n=len(a)
m=len(b)
   
while i<n and j<m:
    if i>0 and a[i]==a[i-1]:
        i=i+1
    elif j>0 and b[j]==b[j-1]:
        
        j=j+1    
        
    elif a[i]<b[j]:
        
        i=i+1
        
            
    elif a[i]>b[j]:
        
        j=j+1
    elif a[i]==b[j]:
        print(b[j])
        i=i+1
        j=j+1
            
#o(m+n) 
        
      
      
