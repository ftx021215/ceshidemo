#爬虫：通过编写程序来获取网络上的资源
#需求：用程序去模拟浏览器，输入一个网址，从该网志中获取到资源或内容
from urllib.request import urlopen
url = "http://www.baidu.com"
resp = urlopen(url)

#print(resp.read().decode("utf-8"))
with open('mybaidu.html',mode='w',encoding='utf-8') as f:
    f.write(resp.read().decode("utf-8")) #读取到的是网页的源代码
print('over')
