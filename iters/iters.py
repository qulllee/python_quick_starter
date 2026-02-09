# 任何可迭代对象都可以作用于for循环，包括我们自定义的数据类型
from collections.abc import Iterable

print(isinstance([1,2,3], Iterable))  # True
print(isinstance((1,2,3), Iterable))  # True
print(isinstance('abc', Iterable))  # True
print(isinstance(123, Iterable))  # False

l = list(range(10,20))

print('-----list for loop-----')
for i in l:
    print(i)

print('-----list enumerate-----')
for i, e in enumerate(l):
    print(f'{i}: {e}')


print('-----tuple for loop-----')
t = tuple(range(10,30, 2))
for i in t:
    print(i)

d = dict(zip(range(10,20), range(100,110)))
print('----- dict for loop-----')
for k in d:
    print(k)
    print(d[k])
    print(d.get(k))

print('----- dict items for loop-----')
for k, v in d.items():
    print(f'{k}: {v}')

print('----- dict enumerate for loop-----')
for idx,kv in enumerate(d):
    print(f'{idx}: {kv}')

print('----- dict values for loop-----')
for v in d.values():
    print(v)

print('\n===== enumerate函数作用在不同类型的逻辑解析 =====')
print('\n1. enumerate函数的基本工作原理:')
print('   - enumerate(iterable, start=0) 返回一个枚举对象')
print('   - 每次迭代返回一个元组 (index, element)')
print('   - index从start参数指定的值开始计数，默认为0')

print('\n2. enumerate作用在列表(list)上:')
l = list(range(10))
print('   列表:', l)
print('   enumerate(l) 返回: [(0,0), (1,1), (2,2), ..., (9,9)]')
print('   逻辑: 对列表的每个元素进行编号，返回索引和元素值')

print('\n3. enumerate作用在元组(tuple)上:')
t = tuple(range(10))
print('   元组:', t)
print('   enumerate(t) 返回: [(0,0), (1,1), (2,2), ..., (9,9)]')
print('   逻辑: 与列表相同，对元组的每个元素进行编号')

print('\n4. enumerate作用在字典(dict)上:')
d = dict(zip(range(10,20), range(100,110)))
print('   字典:', d)
print('   enumerate(d) 返回: [(0,10), (1,11), (2,12), ..., (9,19)]')
print('   逻辑: 对字典的键(keys)进行编号，返回索引和键值')
print('   注意: enumerate(d) 等价于 enumerate(d.keys())')

print('\n5. enumerate作用在字符串(string)上:')
s = "hello"
print('   字符串:', s)
print('   enumerate(s) 返回: [(0,"h"), (1,"e"), (2,"l"), (3,"l"), (4,"o")]')
print('   逻辑: 对字符串的每个字符进行编号')

print('\n6. enumerate作用在集合(set)上:')
set_example = {1, 2, 3, 4, 5}
print('   集合:', set_example)
print('   enumerate(set_example) 返回: 索引和元素，但顺序不确定')
print('   逻辑: 对集合的元素进行编号，但由于集合无序，索引顺序可能变化')

print('\n7. enumerate的start参数使用:')
print('   enumerate(l, start=1) 返回: [(1,0), (2,1), (3,2), ..., (10,9)]')
print('   逻辑: 索引从指定的start值开始计数')

print('\n8. 重要区别:')
print('   - enumerate(dict): 对字典的键进行编号')
print('   - enumerate(dict.items()): 对字典的键值对进行编号')
print('   - enumerate(dict.keys()): 对字典的键进行编号（与enumerate(dict)相同）')
print('   - enumerate(dict.values()): 对字典的值进行编号')

print('\n9. 实际应用示例:')
print('   场景1: 需要同时获取索引和元素值时')
for idx, value in enumerate(['a', 'b', 'c']):
    print(f'索引{idx}: 值{value}')

print('\n   场景2: 处理字典时需要索引和键值对时')
for idx, (key, value) in enumerate(d.items()):
    print(f'索引{idx}: 键{key} -> 值{value}')

print('\n   场景3: 修改起始索引时')
for idx, value in enumerate(['x', 'y', 'z'], start=100):
    print(f'索引{idx}: 值{value}')

print('\n===== 总结 =====')
print('1. enumerate适用于所有可迭代对象')
print('2. 对列表、元组、字符串：编号元素')
print('3. 对字典：默认编号键(keys)')
print('4. 对集合：编号元素，但顺序不确定')
print('5. 可以通过start参数指定起始索引')
print('6. 在处理字典时，明确使用dict.items()可以获得键值对')