#线程池：一次性开辟一些线程，用户直接给线程池提交任务，人物的调度交给线程池
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

def fn(name):
    for i in range(1000):
        print(name,i)

if __name__ == '__main__':
    #创建线程池
    with ThreadPoolExecutor(50) as t: #创建线程池
    #with ProcessPoolExecutor(50) as t:  创建进程池
        for i in range(100):
            t.submit(fn,name=f'线程{i}')
    #等待线程池里的任务全部执行完毕，才继续执行（守护）
    print('123')
