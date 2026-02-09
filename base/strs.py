#!/usr/bin/env python3
# -*- coding: utf-8 -*-


# 第一个注释：告诉linux/mac系统，这是一个python的可执行程序，windows系统会忽略这个注释
# 第二个注释：告诉python解释器，按照utf-8编码读取源代码，否则源代码中的中文会出现乱码
print("I'm OK!")

print("--------------")

print('''line1
... line2
.... line3''')

print("--------------")

print('''line1
line2
line3''')

print("--------------")

print('A \n B')
# r''不转义内部字符
print(r'A \n B')

print("--------------")

# 获取字符的整数表示
print(ord('A'))
print(ord('中'))
# 将编码转化为对应的字符
print(chr(65))  # A
print(chr(20013))  # 中

# 16进制编码
print('\u4e2d\u6587')  # 中文 4e2d = 20013 = 中

print('------------')

print('ABC')
print(b'ABC')

print('ABC'.encode('ascii'))  # b'ABC'
print('中文'.encode('utf-8'))  # b'\xe4\xb8\xad\xe6\x96\x87'
# print('中文'.encode('ascii'))  # UnicodeEncodeError: 'ascii' codec can't encode characters in position 0-1: ordinal not in range(128)

print(b'ABC'.decode('ascii'))
print(b'\xe4\xb8\xad\xe6\x96\x87'.decode('utf-8'))

# 包含无法解码的字节时，会报错
# print(b'\xe4\xb8\xad\xff'.decode('utf-8'))  # 'utf-8' codec can't decode byte 0xff in position 3: invalid start byte
# 如果只有一小部分无法的字节，可以传入error=ignore忽略错误的字节
print(b'\xe4\xb8\xad\xff'.decode('utf-8', errors='ignore'))

print('------------')

# len对于字符串，计算的是字符数；对于bytes，计算的是字节数，中文通过utf-8编码后通常为3字节
print(len('ABC'))  # 3
print(len(b'ABC'))  # 3
print(len("中文"))  # 2
print(len('中文'.encode('utf-8')))  # 6

print('------------')
# 格式化 %d %f %s %x
# 格式化整数和浮点数时可以指定是否补0和整数与小数的位数
print('%2d - %02d' % (3, 1))  # 3 - 01
print('%.2f' % 3.1415)  # 3.14
print('growth rate: %d %%' % 7)  # growth rate: 7 %

# 使用传入的参数依次替换字符串内的占位
print('Hello, {0}, 成绩提升了 {1:.1f}%'.format('小明', 17.125))  # Hello, 小明, 成绩提升了 17.1%

# f开头的字符串，字符串中的{xxx}，会被对应的变量替换
r = 2.5
s = 3.14 * r ** 2
print(f'The area of circle with radius {r} is {s:.02f}')
