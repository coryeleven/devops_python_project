#!/usr/bin/env python2
# coding=utf-8
import click

'''Click 通过 group 来创建一个命令行组，也就是说它可以有各种参数来解决相同类别的不同问题'''


@click.group()
@click.option('--debug/--no-debug', default=False)
@click.pass_context
def cli(ctx, debug):
    ctx.obj['DEBUG'] = debug


@cli.command()
@click.pass_context
def sync(ctx):
    click.echo('sync')
    click.echo('Debug is %s' % (ctx.obj['DEBUG'] and 'on' or 'off'))


if __name__ == '__main__':
    cli(obj={})
