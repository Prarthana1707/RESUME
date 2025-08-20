s1={10,20,30}
print(s1)
s2=set([20,30,40])#can provide a tuple as well
print(s2)
s4={}
print(type(s4))
s3=set()
print(type(s3))
s1.add(30)
print(s1)
s1.add(30)
print(s1)
s1.add(50)
print(s1)
s1.update([40,50])#can add two elements
print(s1)
s1.update([60,70],[80,90])#can add two lists or any two types
print(s1)
s1.discard(30)
print(s1)#if element is not present does ntg
s1.remove(80)#if element is not present throws error
print(s1)
s1.clear()
print(s1)
del s1#removes the set on the whole
print(len(s2))#uses hash and faster than lsit
print(s3|s2)
print(s3.union(s2))
print(s2&s3)
print(s2.intersection(s3))
print(s3-s2)
print(s3.symmetric_difference(s3))
print(s2.isdisjoint(s3))
print(s2<=s3)#subset
print(s2<s3)#proper subset
print(s2>=s3)#superset
print(s2>s3)#proper superset



