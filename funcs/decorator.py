"""
    装饰器是一个返回函数的高阶函数，在代码运行时动态增加功能
    接受一个函数作为参数，并返回一个函数
"""
import functools
import time


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


print(now())
# 函数对象有一个__name__属性，可以拿到函数的名字
print(now.__name__)  # now


def log(func):
    def wrapper(*args, **kw):
        print('call %s():' % func.__name__)
        return func(*args, **kw)

    return wrapper


print(log(now)())


# 等价于log(now)()
@log
def now2():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


print(now2())


def log2(text):
    def decorator(func):
        def wrapper2(*args, **kw):
            print('%s %s():' % (text, func.__name__))
            return func(*args, **kw)

        return wrapper2

    return decorator


# 等价于log2('execute')(now3)()
@log2('execute')
def now3():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


print(now3())

# 经过装饰器处理，函数的名字都变成了wrapper
print(log(now).__name__)  # wrapper
print(log2('execute')(now).__name__)  # wrapper2


# 用于装饰器作用后，函数名字不再是本来的，如果调用原函数一方依赖函数名做逻辑，那么执行会出错，
# 所以需要把原始函数的__name__属性复制到wrapper函数中

def log3(func):
    @functools.wraps(func)
    def wrapper(*args, **kw):
        print('call %s():' % func.__name__)
        return func(*args, **kw)
    return wrapper


@log3
def now4():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


print(now4.__name__)  # now4