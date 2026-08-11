import requests
url= 'https://www.pearvideo.com/video_1807106'
contId=url.split('_')[1]
videoStatusUrl1 = f'https://www.pearvideo.com/videoStatus.jsp?contId={contId}&mrd=0.13215026980899225'
headers={
    'User-Agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0',
    'Referer':url
}
resp = requests.get(videoStatusUrl1,headers=headers)
dic = resp.json()
srcUrl = dic['videoInfo']['videos']['srcUrl']
systemTime1=dic['systemTime']
srcUrl = srcUrl.replace(systemTime1,f'cont-{contId}')
with open('b.mp4',mode='wb') as f:
    f.write(requests.get(srcUrl).content)
