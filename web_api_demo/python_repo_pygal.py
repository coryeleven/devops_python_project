# -*- coding: utf-8 -*-
# @Time    : 2021/6/4 3:01 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : python_repo_pygal.py
# @Software : PyCharm
import json
import pygal
from pygal.style import LightColorizedStyle as LCS,LightenStyle as LS

import pygal
filename = 'github.json'
with open(filename) as f:
    repo_data = json.load(f)
    print('Total repositores:',repo_data['total_count'])

    repo_items = repo_data['items']
    names,plot_dicts  = [],[]
    for items in repo_items:
        names.append(items['name'])

        star_count_desc = {
            "value" : items['stargazers_count'],

            #在图表显示descriptions
            "label" : str(items['description']),

            #在图表中添加可以单机的连接
            "xlink" : items['html_url']
        }

        plot_dicts.append(star_count_desc)
    print(plot_dicts)
    '''可视化'''
    # my_style = LS('#333366',base_style=LCS)
    # chart = pygal.Bar(style=my_style,x_label_rotation=45,show_legend=False)
    # chart.title = "Python Project on Github"
    # chart.x_labels = names
    # chart.add('',plot_dicts)
    # chart.render_to_file('python_repo.svg')

    '''可视化-定义样式，通过修改my_config 定制图标的外观'''
    my_style = LS("#333366",base_style=LCS)
    my_config = pygal.Config()

    # x 轴数字倾斜30度
    my_config.x_label_rotation = 30
    my_config.show_legend = False

    # title y 轴主标签的字体大小
    my_config.title_font_size = 24
    my_config.label_font_size = 14
    my_config.major_label_font_size = 18

    #将项目名缩短到15
    my_config.truncate_label = 15

    #显示y轴的刻度线
    my_config.show_y_guides = False
    my_config.width = 1000

    chart = pygal.Bar(my_config,style=my_style)
    chart.title = "Python Project on Github"
    chart.x_labels = names
    chart.add('',plot_dicts)
    chart.render_to_file('python_repo.svg')
