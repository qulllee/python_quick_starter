# 生成器是python中一种特殊的迭代器，它能够按需生成值，而不是一次性生成所有值，就像懒加载的数据流，只在需要时才计算下一个值
# 特点：1、内存高效：不一次性存储所有数据，只在需要时生成；2、惰性计算：值按需生成，不是预先计算；3、生成器会记住上次执行的位置
# 优势：1、内存效率：适合处理大数据集；2、性能优化：避免不必要的计算；3、代码简洁：用声明方式表达复杂逻辑；4、可组合性：容易构建数据处理管道；5、状态管理：天然支持状态机模式
# 注意：1、生成器只能遍历一次；2、适合顺序访问，不适合随机访问；3、调试相对困难，因为执行时分散的
# 定义：如果一个函数中包含yield关键字，那么这个函数就不再是一个普通函数，而是一个generator函数，调用generator函数会返回一个generator对象
# generator函数在每次调用next()时候执行，遇到yield语句返回，再次执行时从上次返回的yield语句处继续执行


g = (x for x in range(10))
# 每次调用next()，生成器会生成下一个值，直到计算到最后一个元素，没有更多的元素时，会抛出StopIteration异常
print(next(g))
print(next(g))
print(next(g))

for e in g:
    print(e)

# 无输出：生成器只能遍历一次，遍历完后需要重新创建
for e in g:
    print(e)


def fib(max):
    n, a, b = 0, 0, 1
    # 在循环中设置一个终止条件，否则会产生一个无限序列
    while n < max:
        yield b
        a, b = b, a + b
        n = n + 1
    return 'done'

def getFilb(n):
    f = fib(n)
    while True:
        try:
            x = next(f)
            print(f'fib {x}')
        # 如果要获取到generator函数的返回值，必须捕获StopIteration错误，返回值包含在StopIteration的value中
        except StopIteration as e:
            print(f'final fib(6) : {e.value}')
            break


getFilb(6)

def odd():
    print('step 1')
    yield 1
    print('step 2')
    yield(3)
    print('step 3')
    yield(5)


# 每一次调用generator函数都会创建一个generator对象，多次调用generator函数会创建多个相互独立的generator对象
o = odd()
print(next(o))  # 1
o1 = odd()
print(next(o1))  # 1