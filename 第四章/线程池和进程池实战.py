#1.如何提取单个页面的数据
#2.上线程池，多个页面同时抓取
from lxml import etree
import requests
import csv
from concurrent.futures import ThreadPoolExecutor

from requests import Response

f = open('data.csv',mode='w',encoding='utf-8')
csvwriter = csv.writer(f)

def download_one_page(url):
    #拿到页面源代码
   headers = {
        'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'
    }
    resp =requests.get(url,headers=headers,timeout=5)
    resp.encoding = resp.apparent_encoding # 自动识别编码，防止乱码
    html = etree.HTML(resp.text)
    #提取页面列表数据
    table = html.xpath('//body/div[4]/div[2]/div[2]/div[1]/table')[0] #对应列表所在的位置
    trs = table.xpath('./tr')[1:]
    #拿到每个tr
    for tr in trs:
        txt = tr.xpath('./td/text()')
        #对数据进行简单的处理：\\ /去掉
        txt = (item.replace('\\','').replace('/','') for item in txt)
        #把数据存放在文件
        csvwriter.writerow(txt)
    print(url,'提取完毕')

if __name__ == '__main__':
    with ThreadPoolExecutor(50) as t: #创建线程池，提高效率
        for i in range(1,200):
            #把下载任务提交给线程池
            t.submit(download_one_page,'https://www.17k.com/top/refactor/top100/01_subscribe/01_subscribe__top_100_pc.html')
