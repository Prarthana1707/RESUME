class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None

def middlelist(head):
    if head==None:
        return 
    slow=head
    fast=head
    while fast!=None and fast.next!=None:
        slow=slow.next
        fast=fast.next.next
    print(slow.key)     
        
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
head=temp1
middlelist(head)
