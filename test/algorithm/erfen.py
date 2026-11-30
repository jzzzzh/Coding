"""二分查找：练习模板

仅使用 Python 内置语法、函数及容器，不导入任何库。
请在 pass 处完成实现；下方注释案例给出输入与预期结果，包含常规及边界情况。
完成后可将对应案例复制到函数外运行；类方法的案例需放在类定义之后运行。
辅助函数和类方法的案例可能依赖同文件中的其他函数或方法。
"""


# 题目：给定升序数组和目标值，返回任一匹配元素的从 0 开始的下标；不存在返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert binary_search([1, 3, 5, 7], 5) == 2
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert binary_search([1, 3], 2) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert binary_search([], 1) == -1
def binary_search(nums, target):
    pass


# 题目：给定升序数组，返回第一个大于等于 target 的位置；不存在则返回数组长度。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert lower_bound([1, 2, 2, 4], 2) == 1
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert lower_bound([1, 2], 3) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert lower_bound([], 1) == 0
def lower_bound(nums, target):
    pass


# 题目：给定升序数组，返回第一个严格大于 target 的位置；不存在则返回数组长度。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert upper_bound([1, 2, 2, 4], 2) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert upper_bound([1, 2], 2) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert upper_bound([], 1) == 0
def upper_bound(nums, target):
    pass


# 题目：给定升序数组和目标值，返回其首次和末次出现的下标 [first, last]；不存在返回 [-1, -1]。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_range([1, 2, 2, 2, 4], 2) == [1, 3]
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_range([1, 3], 2) == [-1, -1]
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_range([], 1) == [-1, -1]
def search_range(nums, target):
    pass


# 题目：给定严格升序数组旋转一次后的结果，查找目标值下标；不存在返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_rotated([4, 5, 1, 2, 3], 2) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_rotated([4, 5, 1, 2, 3], 0) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_rotated([1], 1) == 0
def search_rotated(nums, target):
    pass


# 题目：给定严格升序数组旋转一次后的结果，返回其中最小元素的下标。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([3, 4, 5, 1, 2]) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([2, 1]) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([11, 13, 15, 17]) == 0
def find_min_rotated(nums):
    pass


# 题目：给定每行升序且下一行首项大于上一行末项的矩阵，判断目标值是否存在。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) is True
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) is False
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_matrix([], 1) is False
def search_matrix(matrix, target):
    pass


# 题目：给定非负整数 x，返回其平方根的整数部分（向下取整）；不调用开方函数。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert sqrt_int(15) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert sqrt_int(16) == 4
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert sqrt_int(0) == 0
def sqrt_int(x):
    pass


# 题目：给定版本总数 n 和判定函数 is_bad(version)（返回该版本是否错误），返回第一个错误版本号；全部正确返回 n + 1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert first_bad_version(5, lambda v: v >= 4) == 4
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert first_bad_version(1, lambda v: False) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert first_bad_version(5, lambda v: True) == 1
def first_bad_version(n, is_bad):
    pass


# 题目：给定升序重量数组 weights 和天数 days，每天最多运一包裹，返回能在 days 天内运完的最小承载能力。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert min_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert min_capacity([3, 2, 1, 2, 1], 2) == 5
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert min_capacity([1, 2, 3], 5) == 3
def min_capacity(weights, days):
    pass
