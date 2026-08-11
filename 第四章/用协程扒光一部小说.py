import requests
import asyncio
import aiohttp
'''
1.同步操作：访问getCatalog,到所有章节标题和章节 id
2.异步操作：访问getChapterContent下载所有的文章内容
'''
chapter_list=[]
def getCatalog(url):  #url在主函数里
    resp = requests.get(url)
    dic = resp.json()
    for item in dic['data']['novel']['title']:  #item对应每一个章节的名称和cid
        title = item['title']
        itemId= item['itemId'] #获得每个章节的cid
        chapter_list.append(title, itemId)
async def download_chapter(session,title,itemId):
    content_api = f"https://fanqienovel.com/api/reader/full?itemId=[{itemId}"#异步下载单个章节，章节内容接口cid换成真实章节id
    async with session.get(content_api,timeout = aiohttp.ClientTimeout(total=15)) as resp:
        res_json = await resp.json()
        # 根据接口返回格式取出正文，这里是示例字段
        content = res_json["data"]["chapter"]["content"]
        # 简单清洗换行
        content = content.replace("<br/>", "\n")
async def async_task():
    '''异步接口，并发下载全部章节'''
    result_text=[]
    # 复用同一个session
    async with aiohttp.ClientSession() as session:
        tasks = []
        for title, itemId in chapter_list:
            t = asyncio.create_task(download_chapter(session, title, itemId))
            tasks.append(t)
        # 等待全部任务完成，拿到每一章返回的文本
        all_chapter_text = await asyncio.gather(*tasks)
        result_text.extend(all_chapter_text)

    # 主线程统一写入文件，避免异步并发写文件乱码错乱
    with open("西游记.txt", mode="w", encoding="utf-8") as f:
        f.write("西游记\n")
        f.writelines(result_text)
    print("全部章节写入西游记.txt完成！")

if __name__ == '__main__':
    b_id = '7294567301045554191'
    #url=f'https://xxx.baidu.com/api/catalog?book_id={b_id}'
    url=f'https://fanqienovel.com/page/itemId={b_id}'
    getCatalog(url)
    asyncio.run(async_task())

#https://fanqienovel.com/api/reader/full?itemId=7294567356867546174&msToken=MHgguBfeJXQQz_UjzyXF8GLjZeA0M5BNJRBaYiIG_e5r_ZNWNob9KLtC0mL2nIra0acyZvWTU1W2sgVQ0VBTWim52vOEYNQ87KXmRLzrd62KQuqmLbhIaLyXZ6kj96I%3D&a_bogus=YJMx6chCMsm15E3Z-7kz9HkmRzb0YW-DgZEzBh-BzUL7

