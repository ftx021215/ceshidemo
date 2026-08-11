#requests.get() 同步代码--->异步操作aiohttp
#pip install aiohttp

import asyncio
import aiohttp
urls = [
    'https://i1.huishahe.com/uploads/tu/201906/9999/rn1d00a227e9.jpg',
    'https://i1.huishahe.com/uploads/tu/201906/9999/rncadddd6cb7.jpg',
    'https://i1.huishahe.com/uploads/tu/201906/9999/rn6297d91768.jpg'
]
async def download(url): # 发送请求，得到图片内容，保存文件
    name = url.rsplit('/',1)[1] #从右边切，得到[1]的位置的内容
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:  #等价于requets.get
            with open(name,mode='wb') as f:
                f.write(await resp.content.read()) #读取内容是异步的，需要await挂起
    # resp.content.read()  等价于  resp.content
    #s = aiohttp.ClientSession()  <==> requests

async def main():
    tasks=[]
    for url in urls:
        d = asyncio.create_task(download(url))
        tasks.append(d)
    await asyncio.wait(tasks)

if __name__ == '__main__':
    asyncio.run(main())
