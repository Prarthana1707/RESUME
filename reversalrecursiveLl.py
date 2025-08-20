class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None

def reverselist(head):
    if head==None:
        return head
    if head.next==None:
        return head
    rest_head=reverselist(head.next)
    rest_tail=head.next
    rest_tail.next=head
    head.next=None
    
    return rest_head  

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
