# 把一个函数的默认参数给固定下来，返回一个新的函数

import functools

print(int('12', ))  # 12
print(int('10', 2))  # 2

int2 = functools.partial(int, base=2)
print(int2('10'))  # 2
# print(int2.__name__)  # 错误：functools.partial对象没有__name__属性

# 正确的做法：使用functools.update_wrapper来为偏函数添加适当的属性
int2_with_wrapper = functools.partial(int, base=2)
functools.update_wrapper(int2_with_wrapper, int)
print(f"偏函数名称: {int2_with_wrapper.__name__}")
print(f"偏函数文档: {int2_with_wrapper.__doc__[:50]}...")