# -*- coding: utf-8 -*-
# @Time    : 2021/4/13 16:39
# @Author  : 海绵宝宝cory！！
# @FileName: ex_interval.py
# @Software: PyCharm
# @Description: 间隔执行任务

from datetime import  datetime
import  os
from apscheduler.schedulers.blocking import BlockingScheduler

def tick():
    print('Tick! The time is : %s' % datetime.now())

if __name__ == '__main__':
    scheduler = BlockingScheduler()
    #添加一个作业tick,触发器时interval,每3秒执行一次
    scheduler.add_job(tick,'interval',seconds=3)
    print (os.name)
    print('Press Ctrl + {0} to exit'.format('Break' if os.name == 'nt' else 'C'))

    try:
        scheduler.start()
    except (KeyboardInterrupt,SystemExit):
        pass