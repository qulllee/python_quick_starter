# 列表生成式
print(list(range(1,10)))

# 替代for循环，一行语句替代for循环
print([x for x in range(1,10)])
# 把要生成的元素 x*x 放到前面，后面跟for循环
print([x*x for x in range(1,10)])
# for循环后面可以加上if判断
print([x*x for x in range(1,10) if x % 2 == 0])
# 两层for循环，全排列
print([m + n for m in 'ABC' for n in 'XYZ'])
print([x + y for x in (1,3) for y in (8,10)])
print([x + y for x in range(1,3) for y in range(8, 10)])

d = {'x':'A', 'y':'B', 'z':'C'}
print([k + ":" + v for k,v in d.items()])

# x if x % 2 == 0 else -x 能计算出x去值，是一个表达式
# for前面的if...else...是一个表达式, for 后面的if是一个过滤条件，不能带else
print([x if x % 2 ==0 else -x for x in range(1,10)])