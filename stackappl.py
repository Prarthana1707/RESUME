def isbalanced(exp):
    
    
    stack=[]
    for x in exp:
        if x in ('(','{','['):
            stack.append(x)
        else:
            if not stack:
                return False
            elif ismatching(stack[-1],x)==True:
                stack.pop()
            else:
                return False
    if stack:
         return False
    else:
        return True
def ismatching(a,b):
    if a=='(' and b==')' or  a=='[' and b==']' or  a=='{' and b=='}':
        return True
    else:
        return False
    
exp="{[()]}"
print(isbalanced(exp))
        
