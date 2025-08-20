class myhash:
    def __init__(self,b):
        self.bucket=b
        self.table=[[] for x in range(b)]
    def insert(self,x):
        i=x%self.bucket
        self.table[i].append(x)
    def remove(self,x):
        i=x%self.bucket
        self.table[i].remove(x)
    def search(self,x):
        i=x%self.bucket
        return x in self.table[i]
obj=myhash(8)
obj.insert(10)
print(obj.search(10))
