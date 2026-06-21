class parrot:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def sing(self,song):
        return "{} sings {}".format(self.name,song)
    def dance(self):
        return "{} is now dancing".format(self.name) 

blu = parrot("blu",10)
obj = parrot("divya",18)
ob1 = parrot("krish",13)

print(blu.sing("happy"))
print(blu.dance())
print(obj.sing("vaste"))
print(obj.dance())
print(ob1.sing("burk"))
print(ob1.dance())