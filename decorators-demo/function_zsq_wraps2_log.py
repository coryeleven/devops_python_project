# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 18:11
# @Author  : 海绵宝宝cory！！
# @FileName: function_zsq_wrap2.py
# @Software: PyCharm
# @Description:
from  functools import  wraps

def logit(logfile='out.log'):
    def logging_decotator(func):
        @wraps(func)
        def wrapped_function(*args,**kwargs):
            log_string = func.__name__ +  "was called"
            print(log_string)
            with open(logfile,'a') as opened_file:
                opened_file.write(log_string + '\n')
            return func(*args,**kwargs)
        return  wrapped_function
    return  logging_decotator
# @logit()
# def myfunc1():
#     pass
#
# myfunc1()

@logit(logfile="func2.log")
def myfunc2():
    pass

myfunc2()