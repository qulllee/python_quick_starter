# 格式 def 函数名(参数列表):
# 函数名为 蛇形命名
# 没有显示return的函数返回None
import math


def format_age(age):
    if age < 0:
        return "Invalid age"
    else:
        return str(age)


def my_abs(x):
    if x >= 0:
        return x
    else:
        return -x


print(my_abs(-1))


# 参数个数非法异常，编译时检测：python解释器在函数调用时立即检查参数个数是否匹配，如果参数个数不匹配，会在调用时立即抛出TypeError
# 原理：python在函数调用时通过字节码验证参数数量，每个函数都有固定的参数签名，调用时参数数量必须严格匹配
# TypeError: my_abs() takes 1 positional argument but 2 were given
# print(my_abs(1, 2))

# 参数类型非法异常，运行时检测：python是动态类型语言，不会在编译时检查参数类型，类型错误在函数体执行到相关操作时才会被发现
# 原理：python采用鸭子类型"Duck Typing"，关注对象的行为而非类型，类型检查推迟到实际操作时进行，只有当代码尝试对对象执行不支持的操作时才会抛出异常
# TypeError: '>=' not supported between instances of 'str' and 'int'
# print(my_abs('1'))


# 对x进行类型检查，仅允许指定类型
def checked_abs(x):
    if not isinstance(x, (int, float)):
        raise TypeError('bad operand type')
    if x >= 0:
        return x
    else:
        return -x


# 多返回值
# python多返回值实际上是单一返回值，返回值本质上是一个tuple，但是在语法上，返回一个tuple可以省略括号，而多个变量可以同时接受一个tuple，
# 按位置赋给对应的值
def move(x, y, step, angle=0):
    nx = x + step * math.cos(angle)
    ny = y - step * math.sin(angle)
    return nx, ny


x, y = move(100, 100, 60, math.pi / 6)
print(x, y)  # 151.96152422706632 70.0

r = move(100, 100, 60, math.pi / 6)
print(r)  # (151.96152422706632, 70.0)


# 空函数，pass用来作为占位符，如果还没想好实现，可以先放一个pass，让代码可以运行
# 缺少了pass，代码执行会报语法错误
def nop():
    pass


nop()


# ========== 异常执行流程示例 ==========

print("=== 异常执行流程演示 ===")

# 1. 未捕获的异常会中断程序
print("1. 程序开始执行")

# 如果取消注释，下面的代码会导致程序中断
# result = 10 / 0  # ZeroDivisionError: division by zero
# print("这行代码不会被执行，因为上面的异常中断了程序")

print("2. 程序继续执行（因为没有未捕获的异常）")

# 2. 使用try-except捕获异常，程序继续执行
print("3. 开始异常捕获测试")

try:
    result = 10 / 0  # 这里会抛出异常
    print("这行代码不会被执行")
except ZeroDivisionError:
    print("4. 异常被捕获，程序继续执行")

print("5. 程序正常继续执行")


# 3. 多层函数调用中的异常传播
def inner_function():
    print("6. 进入inner_function")
    result = 10 / 0  # 这里抛出异常
    print("这行代码不会被执行")


def outer_function():
    print("7. 进入outer_function")
    try:
        inner_function()
        print("这行代码不会被执行")
    except ZeroDivisionError:
        print("8. outer_function捕获了inner_function的异常")
    print("9. outer_function继续执行")


outer_function()
print("10. 主程序继续执行")

# 4. 异常在不同层级传播的示例
print("\n=== 异常传播示例 ===")


def level3():
    print("level3: 开始执行")
    # 这里会抛出异常
    x = 10 / 0
    print("level3: 这行不会执行")


def level2():
    print("level2: 开始执行")
    level3()
    print("level2: 这行不会执行")


def level1():
    print("level1: 开始执行")
    try:
        level2()
    except ZeroDivisionError:
        print("level1: 捕获到异常，程序继续")
    print("level1: 正常结束")


level1()
print("主程序: 所有函数执行完毕")

# 5. finally块的执行
print("\n=== finally块执行示例 ===")

try:
    print("try块开始")
    # result = 10 / 0  # 取消注释测试异常情况
    print("try块正常执行")
except ZeroDivisionError:
    print("捕获到除零异常")
finally:
    print("finally块总是会执行，无论是否有异常")

print("程序继续执行finally块之后的内容")
