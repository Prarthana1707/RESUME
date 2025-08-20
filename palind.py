def pal(stri,strt,end):
    if strt>=end:
        return True
    return (stri[strt]==stri[end] and pal(stri,strt+1,end-1))
stri=['A','B','C','D']
strt=0
end=len(stri)-1
print(pal(stri,strt,end))
