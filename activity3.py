class teacher:
    species = "human"

    def __init__(self,name,age):
        self.name = name
        self.age = age

pihu = teacher("krish",13)
vani = teacher("divya", 18)

print("krish is a {}" .format(pihu.species))
print("divya is a {}".format(vani.species))


print("{} is {} year old".format(pihu.name,pihu.age))
print("{} is {} years old".format(vani.name, vani.age))