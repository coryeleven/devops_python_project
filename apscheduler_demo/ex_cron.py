# -*- coding: utf-8 -*-
# @Time    : 2021/4/14 9:25
# @Author  : 海绵宝宝cory！！
# @FileName: ex_cron.py
# @Software: PyCharm
# @Description: 定时cron 任务
import os
from datetime import  datetime
from  apscheduler.schedulers.blocking import  BlockingScheduler

def tick():
    print('Tick ! The time is : %s ' % datetime.now())

if __name__ == '__main__':
    scheduler = BlockingScheduler()
    #触发器trigger 传入cron,hour,minute 值为数字或字符串都可以
    scheduler.add_job(tick,'cron',hour= 17,minute=33)
    print (os.name)
    print('Press Ctrl + {0} to exit'.format('Break' if os.name == 'nt' else 'C'))

    try:
        scheduler.start()
    except (KeyboardInterrupt,SystemExit):
        pass