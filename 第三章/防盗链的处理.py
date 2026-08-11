#1.拿到contId
#2.拿到videoStatus返回的json ->srcURL
#3.srcURL里面的内容进行修改
#4.下载视频
#找到想要下载的视频的页面-->检查-->网络-->XHR-->videoStatus进行操作
import requests
#1.拿到contId
url = 'https://www.pearvideo.com/video_1806611' #1806611就是contId,视频网址
contId = url.split('_')[1]#拿到1806611

videoStatusUrl = f'https://www.pearvideo.com/videoStatus.jsp?contId={contId}&mrd=0.9345696883224869'
headers = {
    'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0',
    #防盗链：referer，溯源，当前本次请求的上一级是谁
    'Referer':url  #有的网站需要，有的不需要
}#处理反扒
#2.拿到videoStatus返回的json ->srcURL
resp = requests.get(videoStatusUrl,headers=headers)
dic = resp.json()
srcUrl = dic['videoInfo']['videos']['srcUrl']
systemTime = dic['systemTime']
#这三句得到的是反扒机制链接：https://video.pearvideo.com/mp4/short/20260622/1786179777394-16078432-hd.mp4
#进行替换
srcUrl = srcUrl.replace(systemTime,f'cont-{contId}')

#视频真实链接：https://video.pearvideo.com/mp4/short/20260622/cont-1806611-16078432-hd.mp4
#反扒机制链接：https://video.pearvideo.com/mp4/short/20260622/1786179777394-16078432-hd.mp4
#3.下载视频
with open('a.mp4',mode='wb') as f:
    f.write(requests.get(srcUrl).content)#requests.get获得srcUrl链接中的内容content

