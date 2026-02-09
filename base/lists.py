# 有序列表
classmate = ['tom', 'jack']

print(len(classmate))
# IndexError
print(classmate[0])
# 最后一个
print(classmate[-1])
# 到处第二个
print(classmate[-2])
# 末尾追加
classmate.append('tim')
# 插入
classmate.insert(1, 'jerry')
print(classmate)
# 删除末尾元素
classmate.pop()
print(classmate)
# 删除指定索引
classmate.pop(0)
print(classmate)
classmate.insert(0,'tom')
classmate.append('tim')
print(classmate)
# 替换
classmate[-2] = 'nick'
print(classmate)

# 类型可以不一致
classmate.append(123)
# 可以插入list
classmate.append(['abc', 'def'])
print(classmate)




