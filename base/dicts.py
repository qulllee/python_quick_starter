
scores = {'Tom': 100, 'Jerry': 99, 'Spike': 80}

scores['Jerry'] = 100
print(scores['Tom'])
# KeyError: 获取不存在的key会报错
# print(scores['Tim'])

print(scores.get('Tom'))
# None
print(scores.get('Tim'))
print(scores.get('Tim', -1))
# 判断是否存在
print('Tim' in scores)

# 删除
scores.pop('Spike')
# KeyError: 删除不存在的key会报错
scores.pop('Tim')