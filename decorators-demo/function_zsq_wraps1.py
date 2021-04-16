# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 17:46
# @Author  : 海绵宝宝cory！！
# @FileName: function_zsq_wrap1.py
# @Software: PyCharm
# @Description:
import urllib.request
from functools import wraps

def decoration_name(f):
    # @wraps接受一个函数来进行装饰，并加入了复制函数名称、注释文档、参数列表等等的功能。这可以让我们在装饰器里面访问在装饰之前的函数的属性。
    @wraps(f)
    #通过给形参前面添加*使参数变成一个元组 ，所有传递的参数变成元组的元素
    #**通过给形参前面添加**使参数变成一个字典 ，所有传递的参数变成字典的键值对
    def decoration(*args,**kwargs):
        if not can_run:
            return "Function will not run"
        return  f(*args,**kwargs)
    return decoration
@decoration_name
def func():
    return "Funcion is running"

can_run = True
print(func())
can_run =False
print(func())