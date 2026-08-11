#一般的视频网站是怎么做的？
#用户上传视频--->转码(把视频做处理，2k,1080,标清) ---->切片处理（把单个的文件进行拆分）
#需要一个文件记录：1.视频播放顺序。2.视频存放路径
#一般都会把拆分好的文件放到M3U中   txt   json --->文本，用utf-8编码的M3U文件被称为M3U8
#想要抓取一个视频：
#   1.找到M3U8文件（各种手段）
#   2.通过M3U8下载到ts文件
#   3.可以通过各种手段（不仅是编程手段）把ts文件合并为一个mp4文件
#进入视频页面--->源代码---->搜video或m3u8查看url即视频链接
#再进入视频页面-->检查--->网络XHR---->找到index（一般是这个）--->预览是一堆带#的就是
#requests 只能拿到服务端返回的原始 HTML，不会执行页面 JavaScript；页面数据由 JS 运行后才生成时，需要使用浏览器自动化工具（playwright/selenium）获取渲染完成的页面源码。
'''
流程:
    1.拿到视频页面的源代码
    2.从源代码中提取到m3u8的url
    3.下载m3u8
    4.读取m3u8文件，下载视频
    5.合并视频
'''
import requests
import  re
obj = re.compile(r"url:'(?P<url>.*?)',",re.S) #对应的url是以url:'开头，以',结尾。()里面是想要的网址
url='https://www.eyesgou.com/play/4gznoz-1-1.html'
headers = {
    'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0',
    "Referer": "https://www.eyesgou.com/"
}
resp = requests.get(url,headers=headers,verify=False) #结果是404网站原因
resp.encoding = resp.apparent_encoding
print(resp.text)#1.拿到源代码
m3u8_url = obj.search(resp.text).group('url') #从源代码中提取到m3u8的url
print(m3u8_url)
resp.close()
#下载m3u8文件
resp2 = requests.get(m3u8_url,headers=headers,verify=False)#下载m3u8
with open('哲仁王后.m3u8',mode='wb') as f:
    f.write(resp2.content)
resp.close()
print('下载完毕')
#wodegfdgd
#解析m3u8文件
n=1
with open('哲仁王后.m3u8',mode='rb') as f: #读取m3u8文件，下载视频
    for line in f:
        line = line.strip()  #先去掉空格，空白，换行符
        if line.startswith('#'): #如果是以#开头的，则不要
            continue
        #下载视频片段
        resp3 = requests.get(line,headers=headers,verify=False)
        f = open(f'video/{n}.ts',mode='wb') #将下载的文件放到video文件夹中
        f.write(resp3.content)
        f.close()
        resp3.close()
        n+=1
        print(n+1)