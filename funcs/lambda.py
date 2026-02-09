# 关键字lambda表示匿名函数，冒号前面的x表示函数参数。
# 匿名函数有个限制，就是只能有一个表达式，不用写return，返回值就是该表达式的结果。

f = lambda x: x * x
print(f(5))

def power(x, n):
    return lambda:  x ** n

print(power(2, 3)())