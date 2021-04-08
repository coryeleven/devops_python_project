# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 16:15
# @Author  : 海绵宝宝cory！！
# @FileName: paramikoSftp.py
# @Software: PyCharm
# @Description: sftp上传下载

import paramiko
import os

ssh = paramiko.SSHClient()
trans = paramiko.Transport("8.136.2.245:22")
trans.connect(username="root",password="Cory#123")
#建立连接，指定SSHClient 和 _transport
ssh._transport = trans
stdin,stdout,stderr = ssh.exec_command(" date && ls -rtlh ")
print(stdout.read().decode())

#实列化一个sftp对象，指定连接的通道
sftp = paramiko.SFTPClient.from_transport(trans)
sftp.get("/root/docker.service","1.service")
sftp.put("Readme","/root/Readme")
stdin,stdout,stderr = ssh.exec_command("ls -rtlh ")
print(stdout.read().decode())
ssh.close()
os.remove("1.service")