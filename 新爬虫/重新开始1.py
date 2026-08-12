'''import requests
resp = requests.get('https://static1.scrape.cuiqingcai.com/')
print(resp.text)
'''
from omegaconf.resolvers.oc.dict import values

'''import requests
data = {
    'name':'germey',
    'age':'25'
}
resp = requests.post('http://httpbin.org/get', data=data)
print(resp.text)
print(type(resp.status_code),resp.status_code)#查看状态码
print(type(resp.headers),resp.headers)#查看请求头
print(type(resp.cookies),resp.cookies)#查看cookies
print(type(resp.url),resp.url)#查看网址'''

'''import requests
resp = requests.get('https://github.com/favicon.ico')#爬取github的图标
with open('favicon.ico',mode='wb') as f:
    f.write(resp.content)
'''
'''import requests
files = {'file':open('favicon.ico','rb')}
resp = requests.post('http://httpbin.org/post', files=files)
print(resp.text)'''
#获取和设置cookies
'''import requests
resp = requests.get('http://www.baidu.com')
print(resp.cookies)
for key,value in resp.cookies.items(): #resp.cookies.items()产出(k,v)元组，只用一个变量接收，key实际是元组，不能直接字符串相加；
    print(f"{key}={value}")'''
'''import requests
headers = {
    'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0',
'cookie':
'octo=GH1.1.346504234.1783525549; _device_id=d0db8b35a4377d108e432a8684f82ba1; GHCC=Required:1-Analytics:1-SocialMedia:1-Advertising:1; MicrosoftApplicationsTelemetryDeviceId=955730fa-0f6b-4917-8f9b-237d9300f50d; MSFPC=GUID=224e99f24ee84dc0a5b3ddc59aa068fd&HASH=224e&LV=202601&V=4&LU=1769436247259; datadome=qrptdznMENKmQA1BiWgu8ZRLW8_SPRpJASLXLB8BidCEjZiX3N2nC6RS9SML1vhHnE_2uk2pMk3mjX_ddLCfJlJQ8RsQNZhcg7kVq5EVvnmRmtCFe9JWE9kgxHdH1Fti; saved_user_sessions=311385913%3AMyEYUrxBhqZ-PC4Zfc-Vs_SywUEH4cvolrNaE8EyATgqA7XU; user_session=MyEYUrxBhqZ-PC4Zfc-Vs_SywUEH4cvolrNaE8EyATgqA7XU; __Host-user_session_same_site=MyEYUrxBhqZ-PC4Zfc-Vs_SywUEH4cvolrNaE8EyATgqA7XU; logged_in=yes; dotcom_user=ftx021215; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; cpu_bucket=xlg; preferred_color_mode=light; tz=Asia%2FShanghai; _gh_sess=a3nZ2tY96fHv31DlF7wkFrdst64KtFT%2FlUy9rM%2B%2Fo1CVJI1S6UWpTNbWMe0sj6WuPwO3SZSHUfKUa6Pf%2FEWQBepCkTXkXkjsVpm3hVPDtLL3s%2F%2BxIUfP3CLtVTEac%2FBDDNibtZ4Vxmki11GiCzvIOCW3W9uToeTwL3SuTwAMtcStJKyatrLxqnnrakfaW%2Bnpv3H%2FdCSILuBF9pfrV7%2Ben7m1uWsYa2bcWZDduqZ7QXjGJ9rO4a4gdCeQB51Dhx%2B2pmv9jWQPQH9DDRnaPVDJ9Dbd7oB0fH9j%2B4lbQD5W7WJ3LB8uwJC5mkwQC4wQm%2BA6ie9MB3fSdJRcGy0M3BoAFteJViKSZ4n2e6J5H1JSFD7%2B5FjySGYy7nYWiU0iDLNF--FL7J%2BGxwPs4x%2FpTL--WnZw8Be4OQlAxzmxcRVLRw%3D%3D'
}
resp = requests.get('https://github.com/',headers=headers)
print(resp.text)'''

'''s = requests.Session()
s .get('http://httpbin.org/cookies/set/number/123456789')#自己设置的cookie：123456789
r = requests.get('http://httpbin.org/cookies')#请求cookie
print(r.text)
'''
#处理SSL证书验证
'''import requests
resp = requests.get('https://static1.scrape.cuiqingcai.com/',verify=False)
print(resp.status_code)'''
'''#超时设置
import requests
resp = requests.get('https://httpbin.org/get',timeout=1)
print(resp.status_code)'''
'''#身份认证
#requests自带的身份认证功能，通过auth参数设置
import requests
from requests.auth import HTTPBasicAuth
resp = requests.get('http://static3.scrape.cuiqingcai.com/',auth=HTTPBasicAuth('admin','admin'))
print(resp.status_code)'''
#代理设置 proxies
import requests
proxies = {
    'http':'http://10.10.10.10:1080' ,#自己找免费代理
    'https':'http://10.10.10.10:1080'
    #若需要身份认证则: 'https':'http://user:password@10.10.10.10:1080/'
}
requests.get('http://httpbin.org/get',proxies=proxies)
