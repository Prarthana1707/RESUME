class Node:
    def __init__(self,data):
        self.data=data
        
        self.next=None
def sortedinsert(h,x):
    temp=Node(x)
    if head==None:
        return temp
    elif x<head.data:
        temp.next=head
        return temp
    else:
        curr=h
        while curr.next!=None and x>curr.next.data:
            curr=curr.next
        temp.next=curr.next
        curr.next=temp
        return h
def printlist(head):
    temp=head
    while(temp!=None):
        print(temp.data)
        temp=temp.next
        
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
head=temp1
sortedinsert(head,25)
printlist(head)       
        
