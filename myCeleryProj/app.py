# -*- coding: utf-8 -*-
# @Time    : 2021/4/16 23:57
# @Author  : 海绵宝宝cory！！
# @FileName: app.py
# @Software: PyCharm
# @Description:

from __future__ import absolute_import
from celery import  Celery


app = Celery("myCeleryProj",include=["myCeleryProj.tasks"])
app.config_from_object("myCeleryProj.settings")
if __name__ == '__main__':
    app.start()
