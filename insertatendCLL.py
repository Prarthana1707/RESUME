class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insert(head,k):
    nn=Node(k)
    temp=head
    if head==None:
        return nn
    while(temp.next!=head):
       
        temp=temp.next
    temp.next=nn
    nn.next=head
    
    return head
        
    
def printlist(head):
    print(head.data)
    temp=head.next
    while(temp!=head):
        print(temp.data)
        temp=temp.next
head=Node(25)
head.next=Node(15)
head.next.next=Node(35)
head.next.next.next=Node(45)
head.next.next.next.next=head
head=insert(head,55)
printlist(head)
