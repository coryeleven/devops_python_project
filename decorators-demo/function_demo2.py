# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 16:54
# @Author  : 海绵宝宝cory！！
# @FileName: function_demo2.py
# @Software: PyCharm
# @Description: 函数嵌套与调用

#函数的基本使用
# def hi(name="cory"):
#     return "hi\t" + name
# print(hi())

#函数赋值变量
# greet = hi
# print(greet)
# print(greet())

# del hi
# # print(hi())
# print(greet())

print("\n函数中定义另外一个函数，函数嵌套函数，全部输出函数")
def hi(name="audi"):
    print("noe you are inside the hi() function")
    def greet():
        return "now you are inside the greet() function"
    def welcom():
        return "now you are inside the welcom() function"
    print(greet())
    print(welcom())
    print("now you are back in the hi() function")

hi()

print("\n函数中执行另一个函数")
def hi(name="audi"):
    def greet():
        return "now you are inside the greet() function"
    def welcom():
        return "now you are inside the welcom() function"
    if name == "audi":
        return  greet
    else:
        return  welcom
a = hi()
print(a)
b = hi(name="123123")
print(b())