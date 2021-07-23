# 导入模块
from wxpy import *

# 初始化机器人，扫码登陆
cache_path = True
bot = Bot(cache_path=True)

myself = bot.self
bot.self.add()
bot.self.accept()
bot.self.send('您能收到吗？')
bot.file_helper.send('您好，文件助手！')

