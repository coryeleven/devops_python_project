# -*- coding: utf-8 -*-
# @Time    : 2021/1/22 9:22
# @Author  : 海绵宝宝cory！！
# @FileName: demo.py
# @Software: PyCharm

def say_hello(name,age):
    print("Hello %s,he is %s years old"%(name,age))

say_hello("cory",24)
say_hello(24,"cory")

#通过 给 形参 前面 添加 使参数变成 一个元组 ，所有 传递的参数变成元组的元素
def say_hello1(*args):
    print(args)
say_hello1()
say_hello1('1')
say_hello1(1,2,3,4,5)

#通过 给 形参 前面 添加 使参数变成 一个 字典 ，所有 传递的参数变成 字典 的 键值对
def say_hello2(**args):
    print(args)
say_hello2()
say_hello2(a = 1)
say_hello2(a = 1,b = 2,c = 3,d = 4,e = 5)

def  say_sayhello():
    print("Hello World!")
say_sayhello()

#L ambda 匿名 函数 ,def 函数是语句块，lambda函数是表达式，def 函数拥有函数名，lambda函数没有
A = lambda a:a+1
print(A(2))

# def hello(a,b):
#     return  a+b
# print(hello(2,2))
#
# print(map(hello,range(1,6),range(6,11)))