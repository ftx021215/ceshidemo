'''
1.定位到2020必看片网页
2.从2020必看片中提取子页面的链接地址
3.请求子页面的链接地址，拿到想要的下载地址
在html中 a标签表示超链接<a href='url'>周杰伦</a>周杰伦就是一个超链接,点击后，跳转到url代表的网址中
'''
'''import re
import requests
url = ''
resp = requests.get(url,verify=False) #verify=False去掉安全验证
resp.encoding='gbk' #指定字符集，有的网页源代码可能不是utf-8，这就需要在网页中找编码格式，然后指定字符集
print(resp.text)
#1.从主页定位到2020必看片网页。拿到ul里面的<li>包裹的内容
obj1 = re.compile(r'2020必看热片.*?<ul>(?P<net>.*?)</ul>',re.S)
#先从中匹配到2“2020必看热片”，整个页面中就只有一个2020必看热片”，所以可以直接这样写正则，然后从<ul>开始匹配，到</ul>结束
#2.从2020必看片中提取子页面的链接地址
obj2 = re.compile(r'<a href='(?P<href>.*?)'',re.S) #子页面地址
#3.请求子页面的链接地址，拿到想要的下载地址
obj3 = re.compile(r'正则(?P<moviename>.*?)</br>.*?正则(?P<download>.*?)',re.S)
result1=obj1.finditer(resp.text)
child_list = []
for it in result1:
    ul = it.group('ul')
    #2.从2020必看片中提取子页面的链接地址
    result2 = obj2.finditer(ul)
    for itt in result2:
        #拼接子页面url的地址：域名 + 子页面地址
        child_href=url + itt.group('href').strip('/')
        child_list.append(child_href)  #把子页面url地址把存到列表中

#3.请求子页面的链接地址，拿到想要的下载地址
for href in child_list:
    child_resp = requests.get(href,verify=False)
    child_resp.encoding = 'gbk'
    print(child_resp.text)
    result3 = obj3.search(child_resp.text)#从子页面列表中提取电影下载地址
    print(result3.group('moviename'))
    print(result3.group('download'))'''
