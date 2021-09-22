#!/usr/bin/env python2
# coding=utf-8
import click

'''
望能隐藏显示。option 提供了两个参数来设置密码的输入：
hide_input 和 confirmation_promt，其中，hide_input 用于隐藏输入，confirmation_promt 用于重复输入。
'''


@click.command()
# @click.option('--password', prompt=True, hide_input=True, confirmation_prompt=True)
@click.password_option()
def input_password(password):
    click.echo('password: %s' % password)


if __name__ == '__main__':
    input_password()
