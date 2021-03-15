# -*- coding: utf-8 -*-
# @Time    : 2021/3/15 9:54
# @Author  : 海绵宝宝cory！！
# @FileName: jwt_demo1.py
# @Software: PyCharm
# @Description:
import jwt,time,datetime,base64
from jwt import exceptions

salt = "daknsdlnaslknffsnf"


# 字典
def create_token():
    # 构造headers
    headers = {
        "alg": "HS256",
        "typ": "JWT"
    }

    # 构造payload
    payload = {
        "user_id": 1,
        "username": "cory",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=5)
    }
    result = jwt.encode(payload=payload, key=salt, algorithm="HS256", headers=headers).encode("utf-8")
    return result


if __name__ == '__main__':
    token = create_token()
    print(token)
    print("Expire time:\n" + str(datetime.datetime.utcnow() + datetime.timedelta(minutes=5)))
    signing_input, crypto_segment = token.rsplit(b'.', 1)
    header_segment, payload_segment = signing_input.split(b'.', 1)

    print("\nsigning_input:\t" + str(signing_input),
          "\ncrypto_segment:\t" + str(crypto_segment),
          "\nheader_segment:\t" + str(header_segment),
          "\npayload_segment:\t" + str(payload_segment))


    info = jwt.decode(token,salt,algorithms="HS256")
    print(info)