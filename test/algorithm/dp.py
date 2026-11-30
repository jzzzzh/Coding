"""动态规划 (DP)：练习模板

仅使用 Python 内置语法、函数及容器，不导入任何库。
请在 pass 处完成实现；下方注释案例给出输入与预期结果，包含常规及边界情况。
完成后可将对应案例复制到函数外运行；类方法的案例需放在类定义之后运行。
辅助函数和类方法的案例可能依赖同文件中的其他函数或方法。
"""


# 题目：给定非负整数 n，返回斐波那契数 F(n)，其中 F(0)=0、F(1)=1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert fibonacci(10) == 55
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert fibonacci(0) == 0
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert fibonacci(1) == 1
def fibonacci(n):
    pass


# 题目：每次可爬 1 或 2 阶，给定非负整数 n，返回爬到第 n 阶的方法数；本实现约定 n=0 时返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert climb_stairs(5) == 8
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert climb_stairs(1) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert climb_stairs(0) == 0
def climb_stairs(n):
    pass


# 题目：给定等长的正整数重量 weights、非负价值 values 和非负容量 capacity，每件物品最多选一次，返回不超过容量的最大总价值。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert knapsack([1, 3, 4], [15, 20, 30], 4) == 35
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert knapsack([2], [3], 4) == 3
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert knapsack([], [], 5) == 0
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert knapsack([2], [3], 0) == 0
def knapsack(weights, values, capacity):
    pass


# 题目：给定等长的正整数重量 weights、非负价值 values 和非负容量 W，每种物品可重复选取，返回不超过容量的最大总价值。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert complete_knapsack([1, 3, 4], [15, 20, 30], 4) == 60
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert complete_knapsack([2], [3], 4) == 6
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert complete_knapsack([], [], 5) == 0
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert complete_knapsack([2], [3], 0) == 0
def complete_knapsack(weights, values, W):
    pass


# 题目：给定整数数组，返回严格递增子序列的最大长度；子序列不要求连续，空数组返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([2, 2, 2]) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([]) == 0
def longest_increasing_subsequence(nums):
    pass


# 题目：给定正整数面额 coins 和非负金额 amount，每种硬币可重复使用，返回凑出金额的最少硬币数；无法凑出返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert coin_change([1, 2, 5], 11) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert coin_change([2], 3) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert coin_change([], 0) == 0
def coin_change(coins, amount):
    pass


# 题目：给定两个字符串，返回最长公共子串（必须连续）的长度；任一为空返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_common_substring('abcde', 'abfce') == 2
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_common_substring('aaaa', 'aa') == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_common_substring('abc', 'def') == 0
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert longest_common_substring('', 'abc') == 0
def longest_common_substring(s, t):
    pass


# 题目：给定两个字符串，返回最长公共子序列（可不连续）的长度；任一为空返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_common_subsequence('abcde', 'ace') == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_common_subsequence('abc', 'abc') == 3
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_common_subsequence('abc', 'def') == 0
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert longest_common_subsequence('', 'a') == 0
def longest_common_subsequence(s, t):
    pass


# 题目：给定字符串，返回最长回文子串（连续）的长度；空串返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_substring('babad') == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_substring('cbbd') == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_substring('a') == 1
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_substring('') == 0
def longest_palindromic_substring(s):
    pass


# 题目：给定字符串，返回最长回文子序列（可不连续）的长度；空串返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_subsequence('bbbab') == 4
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_subsequence('cbbd') == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_subsequence('a') == 1
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert longest_palindromic_subsequence('') == 0
def longest_palindromic_subsequence(s):
    pass


# 题目：给定两个字符串 word1、word2，返回将 word1 变成 word2 的最少操作数；操作仅为插入、删除或替换一个字符。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert edit_distance('horse', 'ros') == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert edit_distance('intention', 'execution') == 5
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert edit_distance('', 'a') == 1
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert edit_distance('abc', 'abc') == 0
def edit_distance(word1, word2):
    pass


# 题目：给定整数数组，返回连续子数组的最大和；空数组返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert max_subarray_sum([1]) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert max_subarray_sum([-1, -2, -3]) == -1
# 测试案例 4（输入见调用参数，预期结果见断言）：
# assert max_subarray_sum([]) == 0
def max_subarray_sum(nums):
    pass
