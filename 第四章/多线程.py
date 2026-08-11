#线程：执行单位
#进程：资源单位，每一个进程里面至少有一个线程
#启动每一个进程默认都会有一个主线程

'''def funnc():
    for i in range(1000):
        print('func',i)

if __name__ == '__main__':
    funnc()
    for i in range(1000):
        print('main',i)'''
#多线程的第一种写法
'''
from threading import Thread
def func():
    for i in range(1000):
        print('func',i)
if __name__ == '__main__':
    t = Thread(target=func) #创建线程对象
    t.start()  #多线程状态为可以开始工作的状态，具体执行时间由cpu决定
    #t2 = Thread(...)
    #t2,start()
    for i in range(1000):
        print('main',i)'''
#多线程的第二种写法
from threading import Thread
class MyThread(Thread):  #继承自线程
    def run(self):   #run是固定的  当线程可以执行之后，被执行的就是run()
        for i in range(1000):
            print('子线程',i)
if __name__ == '__main__':
    t = MyThread()
    #t.runn()  是方法的调用，执行后就变成单线程了
    t.start()  #开启线程
    for i in range(1000):
        print('主线程',i)
