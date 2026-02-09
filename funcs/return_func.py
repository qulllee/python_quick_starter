# 闭包：简单说就是内层函数引用了外层函数的变量
# 如果只是读取外层函数变量的值，返回的闭包函数调用正常
#
# 但是如果对外层函数变量进行赋值，由于python解释器会把x当做内层函数的局部变量，便会报错
# 原因是局部变量并没有初始化，如果想要引用外层函数的变量，需要在内层函数加上nonlocal关键字，
# 告诉解释器x不是内层函数的局部变量，而是外层函数的局部变量，它已经进行过初始化

nums = list(range(1, 10))


def sum(nums):
    def f():
        s = 0
        for i in nums:
            s += i
        return s

    return f


# 传递的是nums的引用，而不是副本
f1 = sum(nums)
f2 = sum(nums)
print(f1())
nums.append(10)
print(f2())
print(f1())


def count():
    fs = []
    for i in range(1, 4):
        def f():
            return i * i

        fs.append(f)

    return fs


# 由于f1，f2，f3并非马上运行，当3个函数都返回时，i已经变成了3
# 返回函数时不要引用任何循环变量，或者后续会发生变化的变量
f1, f2, f3 = count()
print(f1(), f2(), f3())


def count2():
    fs = []
    for i in range(1, 4):
        idx = i

        def f():
            return idx * idx

        fs.append(f)

    return fs


# 仍是3
f1, f2, f3 = count2()
print(f1(), f2(), f3())


# 让循环变量函数立刻执行，执行函数中绑定返回函数
def count3():
    fs = []
    for i in range(1, 4):
        def f(i):
            def g():
                return i * i

            return g

        fs.append(f(i))  # f(i)立刻被执行，因此i的当前值被传入f()

    return fs


f1, f2, f3 = count3()
print(f1(), f2(), f3())


def incr():
    x = 0

    def f():
        return x + 1  # x


def decr2():
    x = 0

    def f():
        nonlocal x  # 告诉解释器x不是内层函数的局部变量，而是外层函数的局部变量
        x += 1
        return x

    return f


print(decr2()())  # 1
print(decr2()())  # 1