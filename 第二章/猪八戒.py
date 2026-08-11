#1.拿页面源代码
#2.提取和解析数据
import requests
from lxml import etree

url = 'https://www.zbj.com/fw/?k=saas'
headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
resp = requests.get(url,headers=headers)
#print(resp.text)
#解析
html = etree.HTML(resp.text) # HTML作用是将html源码进行加载
#拿到每一个服务商的div
divs = html.xpath('/html/body/div[2]/div/div/div[3]/div[1]/div[4]/div/div[2]/div/div[2]/div')
for div in divs:  #每一个服务商的信息
    #/div/div/div[3]/div[1]/div[4]/div/div[2]/div/div[2]/div[1]/div/div[3]/div[1]/span
    #price = div.xpath("./div/div/div[3]/div[1]/span/text()")[0].split('￥')
    #price = div.xpath('./div/div/div[3]/div[1]/div[4]/div/div[2]/div/div[2]/div[1]/div/div[3]/div[1]/span/text()')
    price = div.xpath('.//span/text()')
    title = 'saas'.join(div.xpath('./div/div[2]/div[2]/div/span/text()'))
    com_name = div.xpath('./div/div[4]/div/div/text()')
    #//*[@id="__layout"]/div/div[3]/div[1]/div[4]/div/div[2]/div/div[2]/div[1]/div/div[5]/div/div/div
    print(price)
    print(title)
    print(com_name)
