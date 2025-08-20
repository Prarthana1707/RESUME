class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None

def reverselist(curr,prev=None):
    if curr==None:
        return prev
    next=curr.next
    curr.next=prev
    
    
    return reverselist(next,curr) 

def printlist(head):
    temp=head
    while(temp!=None):
        print(temp.key)
        temp=temp.next
 
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
head=temp1
head=reverselist(head)
printlist(head)
