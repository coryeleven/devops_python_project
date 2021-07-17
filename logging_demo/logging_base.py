import logging
import os
import sys
import time

dir_name = sys.path[0] + '/logs/'
if not os.path.exists(dir_name):
    os.mkdir(dir_name)
log_name  = dir_name + time.strftime('%Y%m%d%H', time.localtime(time.time())) + '.log'


# 1.创建logger,并设置Log等级总开关
logger = logging.getLogger()
logger.setLevel(level=logging.DEBUG)
# 2.创建Handler,用于写日志到文件
handler= logging.FileHandler(log_name,mode='a')
# 3.定义handler的输出格式
formatter = logging.Formatter('%(asctime)s - %(filename)s - %(funcName)s -  %(levelname)s - %(message)s')
# 4.输出到file的log等级的开关,日志的格式指定
handler.setLevel(logging.DEBUG)
handler.setFormatter(formatter)
# 5.输入日志到 stdout,日志格式指定
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)
console.setFormatter(formatter)
# 6.将logger添加到handler里面
logger.addHandler(handler)
logger.addHandler(console)

logger.info('Start output log')
