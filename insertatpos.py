class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def insertatpos(h,k,p):
    
    temp=Node(k)
    if p==1:
        temp.next=h
        h=temp
    else:
        t=h
        for i in range(p-2):
            
       
            
            t=t.next
            
        
    
    
    temp.next=t.next
    t.next=temp
    
   
    return h    
def printlist(h):
    temp=h
    while(temp!=None):
        print(temp.key)
        temp=temp.next        
        
        
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
h=temp1
p=int(input("Enter the position"))
h=insertatpos(h,80,p)


printlist(h)
