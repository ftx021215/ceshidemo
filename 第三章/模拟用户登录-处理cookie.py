#登录——————得到cookie
#带着cookie去请求书架的url-->书架上的内容
#必须把上面的两个操作连起来
#可以使用session进行请求->session可以认为是一连串的请求，在这个过程中的cookie不会丢失
import requests
#会话
session = requests.session()
data = {
    "loginname":"13793713730"
    'password':"fan123369"
}
#1.登录
url='https://passport.17k.com/login'  #我没找到loign这个请求，要在这个里面看是get还是post
resp = session.get(url,headers=data)
print(resp.text)
print(resp.cookies)#看cookie

#2.那书架上的数据
#刚才的那个sesion中是由cookie的，直接用
resp = session.get('https://user.17k.com/ck/author2/shelf?page=1&appKey=2406394919')
print(resp.json())

#不官方的用法如下：找到书架页面的 XHR
'''resp = requests.get('https://user.17k.com/ck/author2/shelf?page=1&appKey=2406394919',headers={
    'Cookie':
'GUID=a27bed24-e15b-4f2f-8efb-abcdd7c0d905; Hm_lvt_9793f42b498361373512340937deb2a0=1786155700; HMACCOUNT=8D8AB3B7B65F2F7B; sajssdk_2015_cross_new_user=1; _c_WBKFRo=vO5DZgf4sqBmsguMyDNj8jmgqDpp7Tt7jWTQHieL; _nb_ioWEgULi=; c_channel=0; c_csc=web; accessToken=avatarUrl%3Dhttps%253A%252F%252Fcdn.static.17k.com%252Fuser%252Favatar%252F10%252F10%252F65%252F104566510.jpg-88x88%253Fv%253D1786156246000%26id%3D104566510%26nickname%3D%25E7%2588%25B1%25E5%2590%2583%25E6%25A6%2586%25E9%2592%25B1%25E7%259A%2584%25E9%25B1%25BC%26e%3D1801708849%26s%3D25446824c0ff9391; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%22104566510%22%2C%22%24device_id%22%3A%2219fdf2d1e5ae86-059724302f252e8-4c657b58-1327104-19fdf2d1e5b1e01%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22%22%2C%22%24latest_referrer_host%22%3A%22%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%7D%2C%22first_id%22%3A%22a27bed24-e15b-4f2f-8efb-abcdd7c0d905%22%7D; ssxmod_itna=1-Qqfx0GitKxyQG0D2mDIxYL4mxQK5WK5DtDzxCy5G7Du1xjKid8DUQQdozr3cY47we4/eOAhx3MB6qDsxoxiNDAxq0iDC_eQDniCvNwe43EEIKomjw0DsdVE1O_Kw=R90bMx5Yf6N4=auIY8lI1Ki4xmD0aDmKDU=GKzr4DxOPD5xDTDWeDGDD3DmWwDiy5D0KDj0EAp8fvDYPDE0oDaxDbDievF4GCiDDCr6Y5LlExDG543QENKQdUdRkYwtDUbYxvD7y3DlPxCkDvV9ZyKA3Uas1jdOoDXctDvOS5L9Y5uloLvKdoqUnGm0i8Ae/r4qD5oidK7=8O5=iqojDoAeLh55GDC25MAskniDDf1Cet8Y6Yx=SUB=XS1Nbii9Yx6AhxCvpQTq=G59QhY4ui_7S0seerGTZDi4mGeBq6li4eoxIDbnN9Ap/QimF5s9rbDa7GKqODxD; ssxmod_itna2=1-Qqfx0GitKxyQG0D2mDIxYL4mxQK5WK5DtDzxCy5G7Du1xjKid8DUQQdozr3cY47we4/eOAhx3MBr4DWmlxGKb=0x7P=8eraRT48YDGN7qA4Lxcxb4kKIXu84dhCCr_/8GjKyswdISunlYHCAZcDoYHzqlINyouOqW7zyrYs2o2Dcxwe=IAxhgTk0lnw0PAIqI9ELE273KKx5fOLXo9AtFi7AEcOOb2OvpfHWppL_=9FmfoxW1Yh0CAOPwlpSZjFq4oQdy80VUG1VbgGDVp0pEvUR_zweqgTw1thNPLe6=Dmq7kuE1NOkV9D4pZGmK4c9buaYuj9Tj_Km_cAevCYpKBT_Dm6FBfnuK1cAIexER1z_vYIzj5g_Az9ea_9ktnV3vsnuRCEQXwKbGNDHsCaw89k75EBegnezlTfBu4MwA38FnFRfvG33R_56jaz7eCI7DggGzRFXa9BTeki76WtqM4kmeipQpr_zTka7QT0hInrlm9KTxdfhnbQcWk_k7RRPdCBDkToQk4HbVpiDy86_zR83E_ZD7BnlGDwOKmv7gGmM2YvKUummkkbZzmmz_Pha3aCi76HfGH__bPNGK9218i4Rfhq_xmkCDU0OFWYhx7UusbXg2N4_YK0qehK_bukUe9xuPD; Hm_lpvt_9793f42b498361373512340937deb2a0=1786158393'
})
print(resp.json())'''
