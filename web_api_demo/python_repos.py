# -*- coding: utf-8 -*-
# @Time    : 2021/6/2 5:51 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : python_repos.py
# @Software : PyCharm
import  requests,json
# url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
# header = {
#     "user-agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36"
# }
#
# """使用user-agent 进行UA伪装"""
# response = requests.get(url=url,headers=header)
#
# #将API 响应的结果存入到一个变量中
# response_dict = response.json()
# print("status code:",response.status_code)
# print(response_dict.keys())

#json 持久化存储
file_name = 'github.json'
# with open(file_name,'w') as f :
#     json.dump(response_dict,f,ensure_ascii=False)

with open(file_name) as f:
    btc_data = json.load(f)  # 1
    print(btc_data.keys())
    print("Total repositories:",btc_data['total_count'])
    print("Repositories returned :",len(btc_data['items']))

    '''研究返回的第一个repo'''
    btc_datas = btc_data['items'][0]
    print("repositorie len :",len(btc_datas))
    for i in btc_datas:
        print("keys:\t",i)
    print("\nSelected information about first repository:")
    print("Name:",btc_datas['name'])
    print("Owners:",btc_datas['owner']['login'])
    print("Stars:",btc_datas['stargazers_count'])
    print("Repository:",btc_datas['html_url'])
    print("Created:",btc_datas['created_at'])
    print("Updated:",btc_datas['updated_at'])
    print("Description:",btc_datas['description'])

    '''遍历列表中的值'''
    btc_datas = btc_data['items']
    for btc_dict in btc_datas:
        print("keys:\t",btc_dict)
        print("\nSelected information about first repository:",btc_dict['name'])
        print("Name:",btc_dict['name'])
        print("Owners:",btc_dict['owner']['login'])
        print("Stars:",btc_dict['stargazers_count'])
        print("Repository:",btc_dict['html_url'])
        print("Created:",btc_dict['created_at'])
        print("Updated:",btc_dict['updated_at'])
        print("Description:",btc_dict['description'])
