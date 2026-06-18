# # lớp cha 
# class Animal():
#     def __init__(self,name,type):
#         self.name = name 
#         self.type = type
#     def breed(self):
#         print("Đây là 1 loại động vật")
# class Dog(Animal):
#     def __init__(self, name, type,sound):
#         super().__init__(name, type)
#         self.sound = sound
# dog_1 = Dog("Chó corgi", "chân ngắn", "Ẳng ẳng")

# print(f"{dog_1.name} - {dog_1.type} - {dog_1.sound}")


class A:
    def init (self):
        pass

class B(A) :
    def init (self):
        super() ._init_()

def show(self):
    print("Đây là lớp C")

class C(A):
    def __init__(self):
        super().__init__()

class D(B, C) :

(self) :