from functools import reduce

lst = [1,2,3,4,5,6,7,8,9,10]

# map：每个数平方
res_map = list(map(lambda x: x*x, lst))
print("map 平方：", res_map)

# filter：保留偶数
res_filter = list(filter(lambda x: x % 2 == 0, lst))
print("filter 偶数：", res_filter)

# reduce：累加求和
res_reduce = reduce(lambda x,y: x + y, lst)
print("reduce 总和：", res_reduce)
