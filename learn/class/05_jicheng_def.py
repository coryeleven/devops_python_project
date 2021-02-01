# -*- coding: utf-8 -*-
# @Time    : 2021/2/1 18:22
# @Author  : 海绵宝宝cory！！
# @FileName: 05_jicheng_def.py
# @Software: PyCharm
class Parent:
    def __init__(self):
        self.name = "Old Cory"
        self.age = 24
        self.gender ="man"
    def cook(self):
        print("do somting about luandun")
class Childen(Parent):
    def __init__(self):
        self.name = "Cory"
        self.age =100
    def cook(self):
        print("do somthing about shizitou")
        Parent.cook(self) #保留父类属性
c= Childen()
print(str(c.age) + "\t"  + str(c.name))
c.cook()


# class WhileError(Exception):
#     def __init__(self,err):
#         Exception.__init__(self,err)
# raise  WhileError("while is not found ")

#类型
class Jclass:
    pass
class Nclass(object):
    pass
print(type(Jclass))
print(type(Nclass))
print(type("a"))
print(dir(Jclass))
print(dir(Nclass))


class A:
    num = 10
class B(A):
    pass
class C(A):
    num = 100
class D(C,B):
    pass
d = D()
print(d.num)

class A:
    num = 10
class B(A):
    pass
class C(A):
    num = 100
class D(B,):
    pass
d = D()
print(d.num)

print("-----------多重继承-----------")
class A(object):
    a = 10
class B(A):
    b = 20

class C(A):
    a = 100
    c = 30
class D(B,C):
    pass
d = D()
print(d.a)
print(d.b)
print(d.c)