# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 18:27
# @Author  : 海绵宝宝cory！！
# @FileName: thread_many.py
# @Software: PyCharm
# @Description: 多线程

import  threading
import paramiko
import  sys
from settings import  host_list
def getConnect(ip,username,password,command,port=22):
    ssh = paramiko.SSHClient()
    policy = paramiko.AutoAddPolicy()
    ssh.set_missing_host_key_policy(policy)

    ssh.connect(
        hostname=ip,
        username=username,
        password=password,
        port=port
    )
    stdin,stdout,stderr = ssh.exec_command(command)
    error = stderr.read().decode()
    result = stdout.read().decode()
    print("-------------------start------------------")
    print("connection success | ip %s" %ip)
    print("result:\n %s" %result)
    if error != "":
        print("error: \n %s" %error)
    print("-------------------done------------------")
    ssh.close()


#多线程并发
def main(host_list,command):
    thread_list = []
    print(host_list)
    for ip,username,password in host_list:
        #threading.Thread 就是用线程来执行我们的功能
        thread = threading.Thread(target=getConnect,args=(ip,username,password,command))
        # 将生成的线程加入到列表中
        thread_list.append(thread)
    for t in thread_list:
        #遍历循环列表，开始执行
        t.start()
    for t in thread_list:
        #遍历循环列表，挂起线程
        t.join()
    print(thread_list)




if __name__ == '__main__':
    # getConnect(
    #     ip="8.136.2.245",
    #     username="root",
    #     password="Cory#123",
    #     command="date && ip a"
    # )
    command = "df -Th && ip a"
    # command = sys.argv[1]  #获取  python .\thread_many.py ls
    main(host_list=host_list,command=command)

