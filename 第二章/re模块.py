import re
import requests
import csv
from 第一章.requests入门03 import headers

url = 'https://movie.douban.com/top250'

headers = {
    'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'
}
resp = requests.get(url,headers=headers)
page_content = resp.text
#解析数据
obj = re.compile(r'<li>.*?<div class="item">.*?<span class="title">(?P<name>.*?)</span>'
                 r'.*?<p>.*?<br>(?P<year>.*?)&nbsp.*?<span class="rating_num" property="v:average">'
                 r'(?P<score>.*?)</span>.*?<span>(?P<num>.*?)人评价</span>',re.S)
result = obj.finditer(page_content)
f = open('data.csv',mode='w',encoding='utf-8')
writer = csv.writer(f)
for it in result:
    '''print(it.group('name'))
    print(it.group("year").strip())
    print(it.group("score"))
    print(it.group("num"))'''
    dic = it.groupdict()
    dic['year'] = dic['year'].strip()
    writer.writerow(dic.values())
f.close()
print('over')
