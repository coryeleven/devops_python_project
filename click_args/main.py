#!/usr/bin/env python2
# coding=utf-8
import click


# 装饰一个函数，使其成为命令行接口
@click.command()
# 装饰一个函数，为其添加命令行参数等
# --count：也可写成：'-c','$c'  随你开心怎么写，试试看
# default: 默认值
# help：解释说明
@click.option('--count', default=1, help='Number of greetings')
# prompt：提示语句，再提示后，输出参数
@click.option('--name', prompt='Your name', help='he person to greet.')
def hello(count, name):
    """Simple program that greets NAME for a total of COUNT times."""
    for x in range(count):
        click.echo('Hello %s!' % name)


if __name__ == '__main__':
    hello()
