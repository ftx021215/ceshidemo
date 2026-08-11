#1.拿到主页面云代码，提取子页面链接地址，href
#2.通过href拿到子页面的内容，从子页面中找到图片的下载地址 img-> src
#下载图片
import requests
from bs4 import BeautifulSoup
import  time
url = 'https://www.umeituku.com/bizhitupian/weimeibizhi/'
#url = 'https://www.umeituku.com/bizhitupian/weimeibizhi/202825.htm'
headers = {
    'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'
}
resp = requests.get(url,headers=headers,verify=False)
resp.encoding='utf-8' #处理乱码
#print(resp.text)
#把源代码交给bs
main_page=BeautifulSoup(resp.text,'html.parser')
alist = main_page.find('div',class_='TypeList').find_all('a')#把范围第一次缩小
#print(alist)
for a in alist:
    href = a.get('href')#1.拿到主页面云代码，提取子页面链接地址，href
    #拿到子页面的源代码
    child_page_resp=requests.get(href)#得到图片下载地址
    child_page_resp.encoding='utf-8'
    child_page_text = child_page_resp.text
    #2.通过href拿到子页面的内容，从子页面中找到图片的下载地址 img-> src
    child_page = BeautifulSoup(child_page_text,'html.parser')
    p = child_page.find('p',align="center")#正则
    img = p.find('img')
    src = img.get('src') #拿到标签的属性值
    #下载图片
    img_resp = requests.get(src)#获取链接
    #img_resp.content #这里拿到的是字节
    img_name = src.split('/')[-1]#拿到url中的最后一个/以后的内容作为图片名
    with open(img_name,'wb') as f:
        f.write(img_resp.content)
    with open('/img'+img_name,mode='wb') as f:
        f.write(img_resp.content)  #将图片内容写入img文件夹
    print('over',img_name)
    time.sleep(1)
print('all over!')
#如果文件夹里存放的是图片或视频，可以将文件夹标记为已排除，可减少消耗
