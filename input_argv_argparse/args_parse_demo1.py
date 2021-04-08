# -*- coding: utf-8 -*-
# @Time    : 2021/4/8 17:42
# @Author  : 海绵宝宝cory！！
# @FileName: args_parse_demo1.py
# @Software: PyCharm
# @Description:
import argparse
def main(args):
    print("--address {0}".format(args.code_address))
    print("--flag {0}".format(args.flag))
    print("--port {0}".format(args.port))
    print("--l {}".format(args.log))


if __name__ == '__main__':
    parse = argparse.ArgumentParser(usage="it's usage tip.",description="help info.")
    parse.add_argument("--address",help="the address  number",dest="code_address")
    parse.add_argument("--flag",choices=['.txt','.jpg','.xml','.png'],default=".txt",help="the file type")
    parse.add_argument("--port",default=8099,type=int,help="the port  number")
    parse.add_argument("-l","--log",default=False,action="store_true",help="active log info.")

    args = parse.parse_args()
    main(args)