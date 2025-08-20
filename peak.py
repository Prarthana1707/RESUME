arr=[1,3,2]
def peakElement( arr):
    N=len(arr)
    for i in range(1,N-1):
            if arr[i]>arr[i+1] and arr[i]>arr[i-1]:
                return True
                
    return False

print(peakElement(arr))
    
