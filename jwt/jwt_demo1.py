# -*- coding: utf-8 -*-
# @Time    : 2021/3/15 17:50
# @Author  : 海绵宝宝cory！！
# @FileName: jwt_demo1.py
# @Software: PyCharm
# @Description:
import  jwt,time

header = {
    "alg":"HS256",
    "typ":"JWT"
}

salt = "12123123sidfsdf"
exp = int(time.time() + 60)

payload = {
    "name":"cory",
    "exp": exp
}

token = jwt.encode(payload=payload,key=salt,algorithm='HS256',headers=header)
print(token)

time.sleep(3)
try:
    info = jwt.decode(token,salt,algorithms='HS256')
    print(info)
except Exception as e:
    print(repr(e))
#
# info_f = jwt.decode(token,'',algorithms='HS256')
# print(info_f)