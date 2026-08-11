#安装requsts
import requests
#query = input('请输入一个你喜欢的明星：')
#国内源
#pip install -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple 包名

#url = f'https://www.sogou.com/web?p=44351200&ie=utf8&query={query}'
url = f'https://www.sogou.com/web?p=44351200&ie=utf8&query=周杰伦'
dic = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'
} #这里是页面检查->网络->在刷新页面后，最上面的那个里面找 user-agent，复制出来的user-agent后面没有：，需要自己在agent后加一个
resp = requests.get(url,headers=dic)#请求,同时处理一个反扒，用一个headers,
print(resp)
print(resp.text) #拿到页面源代码







