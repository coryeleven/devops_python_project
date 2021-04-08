# -*- coding: utf-8 -*-
# @Time    : 2021/4/8 17:33
# @Author  : 海绵宝宝cory！！
# @FileName: getopt_demo1.py
# @Software: PyCharm
# @Description:
import  getopt,sys

def main(argv):
    try:
        options,args = getopt.getopt(argv,"hp:i:",['help','ip=','port='])
    except getopt.GetoptError:
        sys.exit()
    for options,values in options:
        if options in ('-h','--help'):
            print('help')
        if options in ('-i','--ip'):
            print('ip is: {0}'.format(values))
        if options in ('-p','--port'):
            print("port is: {0}".format(values))
if __name__ == '__main__':
    main(sys.argv[1:])
