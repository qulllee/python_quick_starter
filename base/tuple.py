# tuple与list类似，但是tuple一旦初始化就不能再修改
# 如不能执行append、insert、索引赋值

classmate = ('tom', 'jerry', 'jack')
print(classmate)

# 空tuple
empty = ()
print(empty)

# ！！！错误。如此定义的是数字1，因为()即可以表示tuple，又可以表示数学中的小括号。python规定，此时按小括号计算，即数字1
onlyOneNum = (1)

# 只有一个元素的tuple必须末尾加 , 来消除歧义
onlyOneTuple = (1,)

# tuple的不变性是指指向的元素地址不变，但是如果指向的元素本身是可变的，如list，那么list内部元素是可以变化，但是list不能改为其他list变量
listTuple = (1,2,3, ['A', 'B'])
print(listTuple)
print(listTuple[1])
print(listTuple[3][0])
listTuple[3][0] = 'X'
print(listTuple[3][0])
print(listTuple)
