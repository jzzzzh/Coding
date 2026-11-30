"""动态规划 (DP)

总体思路：
- 把大问题拆成有重叠子问题的小问题，用数组记住答案避免重复计算
- 关键三步：定义状态 -> 找转移方程 -> 确定初始值与遍历顺序
- 适合最优值、方案数、能否凑出某状态

常见信号：最优、最多/最少、方案数、背包、序列递推、
子串(连续) / 子序列(可不连续)、回文、编辑距离
"""


# 题目：给定非负整数 n，返回斐波那契数 F(n)，其中 F(0)=0、F(1)=1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert fibonacci(10) == 55
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert fibonacci(0) == 0
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert fibonacci(1) == 1
def fibonacci(n):
    """变体：斐波那契（最基础递推）。

    思路：dp[i] = dp[i-1] + dp[i-2]，滚动两个变量即可 O(1) 空间。
    """
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# 题目：每次可爬 1 或 2 阶，给定非负整数 n，返回爬到第 n 阶的方法数；本实现约定 n=0 时返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert climb_stairs(5) == 8
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert climb_stairs(1) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert climb_stairs(0) == 0
def climb_stairs(n):
    """变体：爬楼梯。

    思路：到第 n 阶只能从 n-1 或 n-2 上来，转移同斐波那契。
    """
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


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
    """变体：0-1 背包。

    思路：每个物品只能选一次；倒序更新容量，保证同一物品不会被重复使用。
    dp[w] = 容量为 w 时的最大价值。
    """
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]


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
    """变体：完全背包。

    思路：每种物品可以重复选取；正序更新容量，使当前物品可被再次使用。
    dp[w] = 容量为 w 时的最大价值。
    """
    n = len(weights)

    dp = [0] * (W + 1)

    for i in range(n):
        for j in range(weights[i], W + 1):
            dp[j] = max(
                dp[j],
                dp[j - weights[i]] + values[i]
            )

    return dp[W]


# 题目：给定整数数组，返回严格递增子序列的最大长度；子序列不要求连续，空数组返回 0。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([2, 2, 2]) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert longest_increasing_subsequence([]) == 0
def longest_increasing_subsequence(nums):
    """变体：最长递增子序列 (LIS)。

    思路：dp[i] 表示以 nums[i] 结尾的 LIS 长度；
    枚举前面更小的 j，取 max(dp[j])+1。
    """
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


# 题目：给定正整数面额 coins 和非负金额 amount，每种硬币可重复使用，返回凑出金额的最少硬币数；无法凑出返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert coin_change([1, 2, 5], 11) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert coin_change([2], 3) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert coin_change([], 0) == 0
def coin_change(coins, amount):
    """变体：零钱兑换（完全背包求最少个数）。

    思路：dp[x] = 凑出金额 x 的最少硬币数；硬币可重复用，容量正向遍历。
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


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
    """变体：最长公共子串（连续）。

    思路：dp[i][j] = 以 s[i-1]、t[j-1] 结尾的公共子串长度；
    相等则 dp[i-1][j-1]+1，否则置 0；全局取 max。
    """
    if not s or not t:
        return 0
    n, m = len(s), len(t)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    best = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                best = max(best, dp[i][j])
    return best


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
    """变体：最长公共子序列 (LCS，可不连续)。

    思路：dp[i][j] = s[:i] 与 t[:j] 的 LCS 长度；
    相等取对角线 +1，否则取左边或上边的较大值。
    """
    n, m = len(s), len(t)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[n][m]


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
    """变体：最长回文子串（连续）。

    思路：dp[i][j] 表示 s[i..j] 是否回文；
    长度为 1/2 先填，更长区间依赖内侧 dp[i+1][j-1]。
    """
    n = len(s)
    if n == 0:
        return 0
    dp = [[False] * n for _ in range(n)]
    best = 1
    for i in range(n):
        dp[i][i] = True
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            best = 2
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                best = length
    return best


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
    """变体：最长回文子序列（可不连续）。

    思路：dp[i][j] = s[i..j] 的最长回文子序列长度；
    两端相等则内侧 +2，否则取砍掉一端后的较大值。
    等价于 s 与 reverse(s) 的 LCS。
    """
    n = len(s)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2 if length > 2 else 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1]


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
    """变体：编辑距离 (Levenshtein)。

    思路：dp[i][j] = word1[:i] 变成 word2[:j] 的最少操作；
    末字符相同取对角线，否则在替换/删除/插入三者中取最小 +1。
    """
    n, m = len(word1), len(word2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j - 1],  # 替换
                    dp[i - 1][j],      # 删除
                    dp[i][j - 1],      # 插入
                )
    return dp[n][m]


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
    """变体：最大子数组和 (Kadane)。

    思路：dp[i] = 以 nums[i] 结尾的最大连续和 = max(nums[i], dp[i-1]+nums[i])；
    滚动一个变量即可，全局取 max。
    """
    if not nums:
        return 0
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best
