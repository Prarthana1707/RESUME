def isempty(stk):
    if stk==[]:
        return True
    else:
        return False
def push(stk,item):
    stk.append(item)
    top=len(stk)-1
def pop(stk):
    if isempty(stk):
        return "underflow"
    else:
        stk.pop()
        return stk
def peek(stk):
    if isempty(stk):
        return "underflow"
    else:
        return stk[-1]
def display(stk):
    print("Top->",stk[-1])
    for i in range(len(stk)-2,-1,-1):
        
        print(stk[i])
        
stk=[]    
while True:
    
    print("Stack Operation:1-push,2-pop,3-peek,4-display:")
    c=int(input("Enter choice"))
    if c==1:
          
          
          item=input("enter your element:")
          push(stk,item)
    elif c==2:
        print(pop(stk))
    elif c==3:
        print(peek(stk))
    elif c==4:
        display(stk)
    else:
        break;
        
        
        
          
        
    
