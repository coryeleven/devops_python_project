# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 17:21
# @Author  : 海绵宝宝cory！！
# @FileName: function_zsq.py
# @Software: PyCharm
# @Description:

def a_new_decoration(a_func):
    def wrapTheFunction():
        print("I am doing som boring work before execting a_funx()")
        a_func()
        print("I am doing som boring work after execting a_funx()")
    return wrapTheFunction


def a_function_requring_decoration():
    print("I am the function which needs som decoration to remove my foul seell")

#调用函数a_function_requring_decoration
a_function_requring_decoration()

#调用a_new_decotaion 函数功能
a_function_requring_decoration = a_new_decoration(a_function_requring_decoration)
a_function_requring_decoration()


print("\n@a_new_decotation装饰器")

def a_new_decoration(a_func):
    def wrapTheFunction():
        print("I am doing som boring work before execting a_funx()")
        a_func()
        print("I am doing som boring work after execting a_funx()")
    return wrapTheFunction

@a_new_decoration
def a_function_requring_docaration2():
    print("I am the function which  needs som a_function_requring_docaration2 to remove my foul seell ")
a_function_requring_docaration2()

#函数被warpTheFunction替代了。它重写了我们函数的名字和注释文档(docstring)。幸运的是Python提供给我们一个简单的函数来解决这个问题，那就是functools.wraps。我们修改上一个例子来使用functools.wraps
print(a_function_requring_docaration2.__name__)

