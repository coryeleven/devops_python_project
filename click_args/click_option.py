#!/usr/bin/env python2
# coding=utf-8
import click


@click.command()
@click.option('--rate', type=float, help='rate')
def show(rate):
    click.echo('rate: %s' % rate)


if __name__ == '__main__':
    show()
