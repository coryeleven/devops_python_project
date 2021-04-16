# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 18:11
# @Author  : 海绵宝宝cory！！
# @FileName: function_zsq_wrap2.py
# @Software: PyCharm
# @Description:
from  functools import  wraps

def logit(func):
    @wraps(func)
    def with_logging(*args,**kwargs):
        print(
            func.__name__ + "was called"
        )
    return with_logging
@logit
def addition_func(x):
    return x + x

result = addition_func(4)


