#协程：当程序遇见了  IO操作的时候，可以选择性的切换到其他任务上。
#在微观上是一个任务一个任务的进行切换，切换条件一般就是IO操作
#在宏观上，我们能看到的其实是多个任务一起执行
#多任务异步操作
#上方所讲的都是在单线程的条件剑侠

import asyncio
import time

'''async def func():
    print('你好啊，我叫赛利亚')

if __name__ == '__main__':
    g = func()  #此时函数是异步的协程函数，此时函数执行得到的是一个协程对象
    asyncio.run(g)  #协程程序运行需要asyncio模块的支持'''
'''async def func1():
    print('你好啊，我叫樊天笑')
    #time.sleep(3)  #异步函数内部阻塞操作必须await；普通time.sleep()、requests 同步请求会卡死事件循环。
    await asyncio.sleep(3)   # 异步sleep，必须加await挂起，一般放在协程对象前面
    print('你好啊，我就樊天笑')

async def func2():
    print('你好啊，我叫王建国')
    await asyncio.sleep(2)
    print('你好啊，我就王建国')

async def func3():
    print('你好啊，我叫曹雪芹')
    await asyncio.sleep(4)
    print('你好啊，我就曹雪芹')

async def main():#所有await、create_task()都必须待在async def函数里面，由asyncio.run()去启动。

    tasks = [  #显式地将协程转换为 Task 对象，确保在异步函数内部所有 async def 调用前都加上了 await 关键字。
        asyncio.create_task(func1()),
        asyncio.create_task(func2()),
        asyncio.create_task(func3())
    ]
    # 等待全部任务完成
    await asyncio.wait(tasks)
if __name__ == '__main__':
    t1 = time.time()
    asyncio.run(main()) #创建事件循环，运行 main 协程，结束后关闭循环。
#不要把asyncio.run()写在 上面的main函数内部，run 只允许调用一次。
    t2 = time.time()
    print(t2 - t1)'''

#爬虫领域的应用
async def download(url):
    print('准备下载')
    await asyncio.sleep(2)  #网络请求，必须是异步的，不能是requests.get()
    print('下载完成')
async def main2():
    urls=[
        'http://www.baidu.com',
        'http://www.bilibili.com',
        'http://www.qq.com'
    ]
    tasks=[]
    #asyncio.create_task()接收的必须是协程对象，不能直接传字符串 url
    for url in urls:
        # 把协程包装成Task对象，丢进事件循环后台执行
        d = asyncio.create_task(download(url))
        tasks.append(d)
    await asyncio.wait(tasks)

if __name__ == '__main__':
    asyncio.run(main2())
