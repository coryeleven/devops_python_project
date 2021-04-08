# -*- coding: utf-8 -*-
# @Time    : 2021/4/8 17:20
# @Author  : 海绵宝宝cory！！
# @FileName: getopt_version.py
# @Software: PyCharm
# @Description:
import sys,getopt


# getopt.getopt(args, shortopts, longopts=[])
# 参数args：一般是sys.argv[1:]。过滤掉sys.argv[0]，它是执行脚本的名字，不算做命令行参数。
# 参数shortopts：短格式分析串。例如："hp:i:"，h后面没有冒号，表示后面不带参数；p和i后面带有冒号，表示后面带参数。
# 参数longopts：长格式分析串列表。例如：["help", "ip=", "port="]，help后面没有等号，表示后面不带参数；ip和port后面带冒号，表示后面带参数。
# 返回值options是以元组为元素的列表，每个元组的形式为：(选项串, 附加参数)，如：('-i', '192.168.0.1')
# 返回值args是个列表，其中的元素是那些不含'-'或'--'的参数。


opts,args = getopt.getopt(sys.argv[1:],'-h-p:-v',['help','datapath=','version'])
for opts_name,args_name in opts:
    if opts_name in ('-h','--help'):
        print('Hello info')
        exit()
    if opts_name in ('-v','--version'):
        print('The current Version is v1.0')
        exit()
    if opts_name in ('-p', '--datapath'):
        datapath = "opts_value"
        print("The datapath is ", datapath)
        # do something
        exit()
if __name__ == '__main__':
    print('this is a test file')