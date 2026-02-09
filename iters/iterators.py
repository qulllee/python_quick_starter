# 凡是可以用于for循环的对象都是Iterable类型
# 凡是可以作用于next()函数的对象都是Iterator类型，它表示一个惰性计算的序列
# Iterable：list、tuple、str、dict、set
# 可以使用iter()函数将Iterable转换为Iterator， 如：iter([1, 2, 3])

# Python的Iterator对象表示的是一个数据流，Iterator对象可以被next()函数调用并不断返回下一个数据，
# 直到没有数据时抛出StopIteration错误。可以把这个数据流看做是一个有序序列，但我们却不能提前知道序列的长度，
# 只能不断通过next()函数实现按需计算下一个数据，所以Iterator的计算是惰性的，只有在需要返回下一个数据时它才会计算。
#
# Iterator甚至可以表示一个无限大的数据流，例如全体自然数。而使用list是永远不可能存储全体自然数的