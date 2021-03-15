# -*- coding: utf-8 -*-
# @Time    : 2021/3/15 16:08
# @Author  : 海绵宝宝cory！！
# @FileName: pay_load.py
# @Software: PyCharm
# @Description:
import  jwt,datetime
from jwt import exceptions

salt = "daknsdlnaslknffsnf"
# 随机的salt密钥，只有token生成者（同时也是校验者）自己能有，用于校验生成的token是否合法

def get_payload(token):
    try:
        # 从token中获取payload【不校验合法性】
        # unverified_payload = jwt.decode(token, None, False)
        # print(unverified_payload)
        # 从token中获取payload【校验合法性】
        info = jwt.decode(token,salt,algorithms="HS256")
        print(info)
    except exceptions.ExpiredSignatureError:
        print("token 已失效")
    except jwt.DecodeError:
        print("token 认证失败")
    except jwt.InvalidTokenError:
        print("非法的token")
if __name__ == '__main__':
    token = input("token input:")
    get_payload(token)
