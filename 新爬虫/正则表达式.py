'''import re
content = 'Hello 123 4567 World_this is a Regex Demo'
print(len(content))
result = re.match('^Hello\s\d\d\d\s\d{4}\s\w{10}',content)
print(result)
print(result.group())
print(result.span())'''
#从一段文本中提取出相关内容，可以使用()括号将想要提取的字符串括起来
#import re
#content = 'Hello 123 4567 World_this is a Regex Demo'
#print(len(content))
# Hello 空格 (多数字) 空格 (多数字) 空格 World
#result = re.match('^Hello\s(\d+)\s(\d+)\sWorld',content)
#print(result)
#print(result.group())
#print(result.group(1))
#print(result.group(2))
#print(result.span())
import re
content = 'Hello 123 4567 World_this is a Regex Demo'
print(len(content))
result = re.match('^Hello.*Demo$',content,re.S)
print(result)
print(result.group())
print(result.span())

#re.findall()搜索整个字符串，然后返回匹配正则表达式的所有内容，返回的是元组
#compile方法：将正则表达式整合成一个正则表达式对象，后面直接调用这个对象即可
'''
content = '45dfsdr872sdfrre'
resp = re.compile(正则表达式)
result1 = re.sub(resp,'',content)
print(result1)
'''