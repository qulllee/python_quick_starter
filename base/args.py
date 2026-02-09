# 参数顺序：必选参数、默认参数、可变参数、命名关键字参数、关键字参数

print('-------------- 默认参数 --------------')


# python参数：必选参数、默认参数、可变参数、关键字参数
# 默认参数：当调用函数时没有传入参数，使用默认参数。默认参数可最大化降低调用函数的难度
#   注意：必选参数在前，默认参数在后，否则python解释器会报错；
#        存在多个默认参数时，把变化大的参数放前面，变化小的参数放后面，
def power(x):
    return x * x


def power_n(x, n):
    s = 1
    while n > 0:
        s = s * x
        n -= 1
    return s


# power_n_default(10) 等价与 power_n_default(10,2)
def power_n_default(x, n=2):
    s = 1
    while n > 0:
        s = s * x
        n -= 1
    return s


# 当不按顺序提供默认参数时，需要把参数名写上
def enroll(name, gender, age=18, city='Beijing'):
    print('name:', name)
    print('gender:', gender)
    print('age:', age)
    print('city:', city)


enroll('Adam', 'M')
enroll('Adam', 'M', 20)
enroll('Adam', 'M', city='Tianjin')

# ========== 默认参数初始化时机详解 ==========

print("\n=== 默认参数初始化时机演示 ===")


# 为什么默认参数在函数定义时就初始化？
# Python的设计选择：函数定义时只执行一次，提高性能

# 示例1：查看默认参数的初始化时机
def demo_default_value(value=print("默认参数在定义时初始化！")):
    """这个函数演示默认参数在定义时的初始化"""
    return value


print("函数定义完成，注意上面的print语句已经执行了")
print("调用函数：", demo_default_value())
print("再次调用：", demo_default_value())

# 示例2：默认参数是可变对象时的陷阱
print("\n=== 可变对象作为默认参数的陷阱 ===")


def problematic_list(inner_list=[]):
    """有问题的函数：使用可变对象作为默认参数"""
    inner_list.append("调用一次")
    return inner_list


# 第一次调用
result1 = problematic_list()
print("第一次调用结果:", result1)  # ['调用一次']

# 第二次调用
result2 = problematic_list()
print("第二次调用结果:", result2)  # ['调用一次', '调用一次']

# 第三次调用
result3 = problematic_list()
print("第三次调用结果:", result3)  # ['调用一次', '调用一次', '调用一次']

print("问题原因：所有调用共享同一个列表对象！")

# 示例3：正确的做法 - 使用None作为默认值
print("\n=== 正确的可变对象默认参数处理 ===")


def correct_list(inner_list=None):
    """正确的函数：使用None作为默认参数"""
    if inner_list is None:
        inner_list = []  # 每次调用时创建新的列表
    inner_list.append("调用一次")
    return inner_list


# 第一次调用
result1 = correct_list()
print("第一次调用结果:", result1)  # ['调用一次']

# 第二次调用
result2 = correct_list()
print("第二次调用结果:", result2)  # ['调用一次']

# 第三次调用
result3 = correct_list()
print("第三次调用结果:", result3)  # ['调用一次']

print("正确做法：每次调用都创建新的列表对象！")

# 示例4：不可变对象作为默认参数是安全的
print("\n=== 不可变对象作为默认参数 ===")


def safe_function(value=0, name="默认名称"):
    """不可变对象作为默认参数是安全的"""
    return f"值: {value}, 名称: {name}"


print(safe_function())  # 值: 0, 名称: 默认名称
print(safe_function(10))  # 值: 10, 名称: 默认名称
print(safe_function(20, "新名称"))  # 值: 20, 名称: 新名称


# 默认参数为可变对象时，初始值需要为None，否则多次调用，会产生数据污染
# 原因：默认参数在函数定义时初始化，后续调用函数时，参数值不会重新初始化，而是使用之前的值
# python函数在定义的时候，默认参数L的值就被计算出来，即[]，因为默认参数L也是一个变量，它指向对象[]，每次调用该函数，如果改变了L的内容，
# 那么下次调用时，默认参数的值便时上次调用后的，不再是函数定义时的[]
def add_end(L=[]):
    L.append('END')
    return L


print([1, 2, 3])  # [1, 2, 3, 'END']
print(['A', 'B', 'C'])  # ['A', 'B', 'C', 'END']
print(add_end())  # ['END']
print(add_end())  # ['END', 'END']


def add_end_2(L=None):
    if L is None:
        L = []
    L.append('END')
    return L


print(add_end_2())  # ['END']
print(add_end_2())  # ['END']

print('-------------- 可变参数 --------------')


# 可变参数：当调用函数时，传入的参数个数是不确定的
# 简单实现，可以将参数设置为list或者tuple，但是调用时需要组装出一个list或者tuple，不太方便
def calc(numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum


print(calc([1, 2, 3]))


# 利用可变参数简化。可变参数numbers接收的是一个tuple
def calc2(*numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum


print(calc2(1, 2, 3))
# 如果已经有一个list或者tuple，可以在前面加*，将list或者tuple的元素变为可变参数传入
print(calc2(*[1, 2, 3]))

print('-------------- 关键字参数 --------------')


# 关键字参数：当调用函数时，允许传入0个或任意个含参数名的参数，这些关键字参数在函数内部自动组转为一个dict
# 作用：扩展函数的功能，如填写表单时，承接非必填参数

def person(name, age, **kw):
    print('name:', name, 'age:', age, 'other:', kw)


person('tom', 18)  # name: tom age: 18 other: {}
person('tom', 18, city='Beijing', job='Engineer')  # name: tom age: 18 other: {'city': 'Beijing', 'job': 'Engineer'}

# 如果已经有了一个dict，可以用**kw把dict参数传进去
# 注意，**kw获得的dict是extra的一份拷贝，对kw的改动不会影响到函数外的extra
extra = {'city': 'Beijing', 'job': 'Engineer'}
person('tom', 18, **extra)

print('-------------- 命名关键字参数 --------------')


# 命名关键字参数：在关键字参数前面加上*，表示命名关键字参数，*后面的参数被视为命名关键字参数
# 关键字参数用户可以传入任意参数，使用命名关键字参数可以限制关键字参数的名字
def person_2(name, age, *, city, job):
    print('name:', name, 'age:', age, 'city:', city, 'job:', job)


# 如果函数中已经有可变参数，那么跟着的命名关键字参数就不再需要特殊分割符*
def person_3(name, age, *args, city, job):
    print('name:', name, 'age:', age, 'args:', args, 'city:', city, 'job:', job)


# 因为没有命名关键参数参数名city、job，故 Beijing 和 Engineer 被视为位置参数传递给args，但是命名参数city、job是必须的，所以执行时会报错
# TypeError: person_3() missing 2 required keyword-only arguments: 'city' and 'job'
# person_3('tom', 18, 'Beijing', 'Engineer')


def person_4(name, age, *, city='Beijing', job):
    print('name:', name, 'age:', age, 'city:', city, 'job:', job)


person_4('tom', 18, job='Engineer')


print('-------------- 参数组合 --------------')


def f1(a, b, c=0, *args, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'args =', args, 'kw =', kw)


def f2(a, b, c=0, *, d, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'd =', d, 'kw =', kw)




f1(1, 2)  # a = 1 b = 2 c = 0 args = () kw = {}
f1(1, 2, 3)  # a = 1 b = 2 c = 3 args = () kw = {}
f1(1, 2, 3, 'a', 'b')  # a = 1 b = 2 c = 3 args = ('a', 'b') kw = {}
f1(1, 2, 3, 'a', 'b', x=99)  # a = 1 b = 2 c = 3 args = ('a', 'b') kw = {'x': 99}
f2(1, 2, d=99, extra=None)  # a = 1 b = 2 c = 0 d = 99 kw = {'extra': None}



args = (1, 2, 3)
kw = {'d': 99, 'x': '#'}
f1(*args, **kw)  # a = 1 b = 2 c = 0 d = 99 kw = {'extra': None}


args = (1, 2, 3,4)
kw = {'d': 99, 'x': '#'}
f1(*args, **kw)  # a = 1 b = 2 c = 3 args = (4,) kw = {'d': 99, 'x': '#'}

args = (1, 2)
kw = {'d': 99, 'x': '#'}

# 对于任意函数，都可以通过类似func(*args, **kw)的形式调用它，无论它的参数是如何定义的。
f2(*args, **kw)  # a = 1 b = 2 c = 0 d = 99 kw = {'x': '#'}