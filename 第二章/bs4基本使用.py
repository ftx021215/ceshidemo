#1.拿到页面源代码
#2.使用bs4进行解析，拿到数据
'''import requests
from bs4 import BeautifulSoup
import csv
url = '网址'
resp = requests.get(url)
f = open('文件名.csv',mode='w',encoding='utf-8')#创建文件存放数据
writer = csv.writer(f)#作用是‌创建一个 CSV 写入器对象‌，该对象专门用于将 Python 数据（如列表或字典）按照标准的 CSV 格式（逗号分隔值）写入到已打开的文件对象 f 中
#解析数据
#1.把页面源代码交给BeautifulSoup处理，生成bs对象
page = BeautifulSoup(resp.text,''html.parser) #指定html解析器
#2.从bs对象中查找数据
#find(标签,属性=值)
#find_all(标签,属性=值)
table = page.find('table',class_='hq_table')  #class 是 python的关键字
#table =page.find('table',attrs={'class':'hq_table'}) #和上一行意思相同，可避免一个class
#拿到所有数据行
trs = table.find_all('tr')[1:] #tr表示一行数据
for tr in trs: #每一行
    tds = tr.find_all('td') #拿到每行中所有的td即每行中的值
    name1 = tds[0].text #.text 表示拿到被标签标记的内容
    name2= tds[1].text  # .text 表示拿到被标签标记的内容
    name3 = tds[2].text  # .text 表示拿到被标签标记的内容
    name4 = tds[3].text  # .text 表示拿到被标签标记的内容
    writer.writerow([name1,name2,name3,name4]) #写入
f.close()
print('over')'''