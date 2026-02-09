
age = 9

# 匹配单值、多值、范围
match age:
    # 守卫条件
    case x if x < 10:
        print(f'< 10 years old : {x}')
    case 10:
        print('10 years old')
    case 11 | 12 | 13:
        print('11-13 years old')
    case 14:
        print('14 years old')
    case _:
        print('not match')


args = ['gcc', 'hello.c', 'world.c']
match args:
    # 匹配一个只包含单个元素 'gcc' 的列表
    case ['gcc']:
        print('gcc: miss source file')
    # 匹配以 'gcc' 为开头，后面至少跟一个元素的列表
    # file1 绑定到第二个元素，*files 捕获剩余的元素
    case ['gcc', file1, *files]:
        print(f'gcc compile: {file1} {files}')
    case ['clean']:
        print('clean')
    case _:
        print('unknown command')