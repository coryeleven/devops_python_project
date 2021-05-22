# -*- coding: utf-8 -*-
# @Time    : 2021/4/16 23:57
# @Author  : 海绵宝宝cory！！
# @FileName: settings.py
# @Software: PyCharm
# @Description:

BROKER_URL = 'redis://:Cory%23123@8.136.2.245:6379/0'
CELERY_RESULT_BACKEND = 'redis://:Cory%23123@8.136.2.245:6379/0'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TASK_RESULT_EXPIRES = 60 * 60 * 24
