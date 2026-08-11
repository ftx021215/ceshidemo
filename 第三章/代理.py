#原理：通过第三方的一个机器发送请求
import requests

#212.58.132.5:8888  免费代理站大爷
proxies = {
    'https':'http://212.58.132.5:8888'
}#用代理IP访问网站
resp = requests.get('https://www.baidu.com',proxies=proxies)
resp.encoding='utf-8'
print(resp.text)




