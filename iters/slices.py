print('-----------list slice----------')

l = list(range(20))

print(l)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
print(l[0:3])  # [0, 1, 2]
print(l[:3])  # [0, 1, 2]
print(l[-3:])  # [17, 18, 19]
print(l[0:10:2])  # [0, 2, 4, 6, 8]
print(l[::2])  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# 复制
copy_l = l[:]
copy_l.append(20)
print(copy_l)
print(l)

print('-----------切片操作是浅拷贝还是深拷贝？-----------')

# 切片操作 l[:] 是浅拷贝（shallow copy）
# 它创建了一个新的列表对象，但列表中的元素仍然是原列表元素的引用

print("\n=== 浅拷贝演示 ===")

# 示例1：包含不可变对象的列表
simple_list = [1, 2, 3, 4, 5]
shallow_copy = simple_list[:]

print("原列表:", simple_list)
print("浅拷贝:", shallow_copy)
print("修改浅拷贝后的列表:")

shallow_copy[0] = 100  # 修改浅拷贝的第一个元素
print("原列表:", simple_list)      # [1, 2, 3, 4, 5] - 不受影响
print("浅拷贝:", shallow_copy)     # [100, 2, 3, 4, 5] - 已修改

print("\n=== 包含可变对象的列表 ===")

# 示例2：包含可变对象（嵌套列表）的列表
complex_list = [[1, 2], [3, 4], [5, 6]]
shallow_copy_complex = complex_list[:]

print("原列表:", complex_list)
print("浅拷贝:", shallow_copy_complex)

# 修改浅拷贝中的嵌套列表
shallow_copy_complex[0][0] = 100  # 修改嵌套列表的第一个元素

print("修改浅拷贝中的嵌套列表后:")
print("原列表:", complex_list)            # [[100, 2], [3, 4], [5, 6]] - 受影响！
print("浅拷贝:", shallow_copy_complex)     # [[100, 2], [3, 4], [5, 6]] - 已修改

print("\n=== 深拷贝演示 ===")

import copy

# 使用深拷贝创建完全独立的副本
deep_copy_complex = copy.deepcopy(complex_list)

print("原列表:", complex_list)
print("深拷贝:", deep_copy_complex)

# 修改深拷贝中的嵌套列表
deep_copy_complex[0][0] = 999

print("修改深拷贝中的嵌套列表后:")
print("原列表:", complex_list)            # [[100, 2], [3, 4], [5, 6]] - 不受影响
print("深拷贝:", deep_copy_complex)       # [[999, 2], [3, 4], [5, 6]] - 已修改

print("\n=== 总结 ===")
print("1. 切片操作 l[:] 是浅拷贝（shallow copy）")
print("2. 浅拷贝创建新容器，但容器内的元素仍然是原对象的引用")
print("3. 对于不可变对象（数字、字符串、元组），浅拷贝是安全的")
print("4. 对于包含可变对象的容器，需要深拷贝来创建完全独立的副本")
print("5. 使用 copy.deepcopy() 进行深拷贝")

print('-----------tuple slice----------')
s = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(s)
print(s[0:3])
print(s[:3])
print(s[-3:])
print(s[0:10:2])
print(s[::2])

print('-----------string slice----------')
str = 'ABCDEFGHIJ'
print(len(str))  # 10
print(str[0:3])  # ABC
print(str[:3])  # ABC
print(str[-3:])  # HIJ
print(str[0:10:2])  # ACEGI
print(str[::2])  # ACEGI
