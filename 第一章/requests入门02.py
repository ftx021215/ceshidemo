import requests
url='https://fanyi.baidu.com/sug'
s = input('请输入你的单词：')
dat={
    'kw': s #form data 咱的是新版浏览器，这个“kw”是在检查-->网络-->负载中查看
}
#发送post请求，发送的数据必须放到字典中，通过data参数进行传递
resp = requests.post(url,data=dat)
print(resp.json()) #json()是将服务器返回的内容直接处理成json即字典dic
resp.close() #关闭resp


