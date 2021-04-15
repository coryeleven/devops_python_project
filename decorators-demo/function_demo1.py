# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 15:39
# @Author  : 海绵宝宝cory！！
# @FileName: function_demo1.py
# @Software: PyCharm
# @Description: 函数的装饰器，以及函数本身与函数功能的区别

def hello():
    return 'nihao'

print(hello()) #hello()代表函数的功能
print(hello) #代表函数本身

A = hello
print(A())

print("\n函数嵌套")
#闭包，在函数内部对嵌套层进行返回或操做
def hello():
    def hi():
        print("nihao")
    return hi
# hello() ==> hi
#hello()() ==> hi()
print("hello 函数本身：" + str(hello()))
print(hello()())


# 函数传参，嵌套调用
print("\n# 函数传参，嵌套调用")
def outer(fun):
    def inner():
        print("inner is start")
        print(fun)
        print("inner is done")
    return inner

# outer('hello 1 ') == inner； <function outer.<locals>.inner at 0x02BAE778>
print(outer("hello 1"))
# outer('hello 1 ')() == inner()
print(outer("hello 2 ")())


#给函数加括号是为了调用函数功能
print('\n嵌套作用域')
def outer(fun):
    def inner():
        print("inner is start")
        fun() #嵌套作用域，这里加（）之后必须传入的fun 必须函数
        print("inner is done")

    return inner

def hello():
    print("I'm hello function")

#outer(hello())()
#这一步，hello变量 等于 将hello函数 作为参数给outer函数调用
hello = outer(hello)
#hello() ==> inner()
print(hello())


#装饰器 @outer
print('\n@outer 装饰器')
def outer(fun):
    def inner():
        print("inner is start")
        fun() #嵌套作用域，这里加（）之后必须传入的fun 必须函数
        print("inner is done")

    return inner
# 装饰器 @outer 将下面相邻的函数作为一个参数传到outer函数并调用
# 装饰器 outer hello ==> outer(hello)
@outer
def hello():
    print("I'm hello function")

hello()