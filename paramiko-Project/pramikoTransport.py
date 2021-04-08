# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 15:57
# @Author  : 海绵宝宝cory！！
# @FileName: pramikoTransport.py
# @Software: PyCharm
# @Description: 交互式运行


import  paramiko

ssh = paramiko.SSHClient()
#实列化一个链接通道，登陆服务器
trans = paramiko.Transport(
    sock = "8.136.2.245:22"
)

trans.connect(
    username="root",
    password="Cory#123"
)
#客户端通道加载
ssh._transport = trans

#创建交互式实例
shell = ssh.invoke_shell()

#执行的命令等待时间
shell.settimeout(1)

shell.send(
    input(">>>>") + "\n"
)

while True:
    try:
        recv = shell.recv(512).decode() #接收返回值
        if recv:
            print(recv)
        else:
            continue
    except:
        command = input(">>>>>") + "\n"
        shell.send(command + "\n")
ssh.close()