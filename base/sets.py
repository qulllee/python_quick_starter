s = {1, 2, 3}
print(s)

# 使用list作为输入
x = set([1, 2, 3])
print(x)
# 重复元素会被去重
y = set([1, 2, 3, 3])
print(y)
y.add(4)
print(y)
y.remove(1)
print(y)

# set可以认为是数学上无序、无重复元素的集合，可以进行数学意义的集合运算
print(x & y)
print(x | y)
print(x - y)