# -*- coding: utf-8 -*-
# @Time    : 2021/3/10 10:41
# @Author  : 海绵宝宝cory！！
# @FileName: base_url.py
# @Software: PyCharm
# @Description:
import base64,urllib.parse

choice = ("\n1.base_url"
          "\n2.presign_url:"
          "\n3:quit\n"
          "\nTell me your choice:")

message = ""

def base64_url():
    base_url = input("Please input base_url:\n")
    print()
    print(base64.urlsafe_b64encode(base_url.encode("utf-8")))

def presign_url():
    p_url = input("Please input presignurl:\n")
    print()
    print(urllib.parse.quote(p_url))


while message != "3":
      message = input(choice)
      if message == "1":
          base64_url()
      elif message == "2":
          presign_url()



