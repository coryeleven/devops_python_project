# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 14:42
# @Author  : 海绵宝宝cory！！
# @FileName: pythonProject.py
# @Software: PyCharm

import  paramiko

#初始化实列
ssh = paramiko.SSHClient()
# #创建默认白名单
konw_host = paramiko.AutoAddPolicy()
# #设置白名单
ssh.set_missing_host_key_policy(konw_host)

ssh.connect(
    hostname = "8.136.2.245",
    port = "22",
    username = "root",
    password = "Cory#123"
)

#远程执行命令
stdin,stdout,stderr = ssh.exec_command("ls -rtlh")
#exec_command 返回的对象都是类文件对象
#stdin 标准输入 用于向远程服务器提交参数，通常用write方法提交
#stdout 标准输出 服务器执行命令成功，返回的结果 通常用read方法查看
#stderr 标准错误 服务器执行命令错误返回的错误值 通常也用read方法
#查看结果，注意在Python3 字符串分为了：字符串和字节两种格式，文件返回的是字节
result = stdout.read().decode()

print(result)

#关闭连接
ssh.close()