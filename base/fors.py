# range(10) 生成一个从0开始小于10的整数序列，使用list()函数将其转换为列表，如list(range(10))
for x in range(10):
    print(x)
    if x == 5:
        continue
    if x >= 80:
        break