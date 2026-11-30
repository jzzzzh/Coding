"""二分查找

总体思路：
- 在有序（或答案具有单调性）的区间上，每次砍掉一半搜索空间
- 核心是写对边界：找精确值、第一个满足、最后一个满足
- 也可对答案二分（如最小容量、最短时间）

常见信号：有序数组查找、边界位置、最小化最大值
"""


# 题目：给定升序数组和目标值，返回任一匹配元素的从 0 开始的下标；不存在返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert binary_search([1, 3, 5, 7], 5) == 2
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert binary_search([1, 3], 2) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert binary_search([], 1) == -1
def binary_search(nums, target):
    """变体：标准二分查找。

    思路：中间值等于目标返回；偏小查右半，偏大查左半。
    """
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# 题目：给定升序数组，返回第一个大于等于 target 的位置；不存在则返回数组长度。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert lower_bound([1, 2, 2, 4], 2) == 1
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert lower_bound([1, 2], 3) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert lower_bound([], 1) == 0
def lower_bound(nums, target):
    """变体：第一个 >= target 的位置（下界）。

    思路：nums[mid] < target 时左边界右移，否则右边界收缩到 mid。
    """
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


# 题目：给定升序数组，返回第一个严格大于 target 的位置；不存在则返回数组长度。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert upper_bound([1, 2, 2, 4], 2) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert upper_bound([1, 2], 2) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert upper_bound([], 1) == 0
def upper_bound(nums, target):
    """变体：第一个 > target 的位置（上界）。

    思路：nums[mid] <= target 时继续往右找，否则收缩右边界。
    """
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left


# 题目：给定升序数组和目标值，返回其首次和末次出现的下标 [first, last]；不存在返回 [-1, -1]。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_range([1, 2, 2, 2, 4], 2) == [1, 3]
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_range([1, 3], 2) == [-1, -1]
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_range([], 1) == [-1, -1]
def search_range(nums, target):
    """变体：查找元素的第一个和最后一个位置。

    思路：用 lower_bound 找起点，upper_bound-1 找终点；不存在则返回 [-1,-1]。
    """
    left = lower_bound(nums, target)
    if left == len(nums) or nums[left] != target:
        return [-1, -1]
    right = upper_bound(nums, target) - 1
    return [left, right]


# 题目：给定严格升序数组旋转一次后的结果，查找目标值下标；不存在返回 -1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_rotated([4, 5, 1, 2, 3], 2) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_rotated([4, 5, 1, 2, 3], 0) == -1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_rotated([1], 1) == 0
def search_rotated(nums, target):
    """变体：搜索旋转排序数组。

    思路：每次至少有一半区间有序；用左端值判断哪半段有序，再决定目标在哪一侧。
    """
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:  # 左半段有序
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # 右半段有序
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


# 题目：给定严格升序数组旋转一次后的结果，返回其中最小元素的下标。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([3, 4, 5, 1, 2]) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([2, 1]) == 1
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert find_min_rotated([11, 13, 15, 17]) == 0
def find_min_rotated(nums):
    """变体：旋转排序数组中的最小值。

    思路：mid 大于右端说明旋转点在左边，答案在 [mid+1, right]；否则答案在 [left, mid]。
    """
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return left


# 题目：给定每行升序且下一行首项大于上一行末项的矩阵，判断目标值是否存在。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) is True
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) is False
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert search_matrix([], 1) is False
def search_matrix(matrix, target):
    """变体：二维有序矩阵按一维二分。

    思路：行优先展开等价于一维升序序列，用 mid 对行列数取商取模取出元素。
    """
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1
    while left <= right:
        mid = (left + right) // 2
        value = matrix[mid // cols][mid % cols]
        if value == target:
            return True
        if value < target:
            left = mid + 1
        else:
            right = mid - 1
    return False


# 题目：给定非负整数 x，返回其平方根的整数部分（向下取整）；不调用开方函数。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert sqrt_int(15) == 3
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert sqrt_int(16) == 4
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert sqrt_int(0) == 0
def sqrt_int(x):
    """变体：在数值区间上二分（函数二分）。

    思路：平方随候选根单调递增，二分出满足 mid*mid <= x 的最大 mid。
    """
    left, right = 0, x
    while left <= right:
        mid = (left + right) // 2
        if mid * mid <= x:
            left = mid + 1
        else:
            right = mid - 1
    return right


# 题目：给定版本总数 n 和判定函数 is_bad(version)（返回该版本是否错误），返回第一个错误版本号；全部正确返回 n + 1。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert first_bad_version(5, lambda v: v >= 4) == 4
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert first_bad_version(1, lambda v: False) == 2
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert first_bad_version(5, lambda v: True) == 1
def first_bad_version(n, is_bad):
    """变体：谓词二分（第一个满足条件的位置）。

    思路：错误版本之后全是错误，满足单调性；照 lower_bound 的写法找第一个为真的版本。
    """
    left, right = 1, n + 1
    while left < right:
        mid = (left + right) // 2
        if is_bad(mid):
            right = mid
        else:
            left = mid + 1
    return left


# 题目：给定升序重量数组 weights 和天数 days，每天最多运一包裹，返回能在 days 天内运完的最小承载能力。
# 测试案例 1（输入见调用参数，预期结果见断言）：
# assert min_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
# 测试案例 2（输入见调用参数，预期结果见断言）：
# assert min_capacity([3, 2, 1, 2, 1], 2) == 5
# 测试案例 3（输入见调用参数，预期结果见断言）：
# assert min_capacity([1, 2, 3], 5) == 3
def min_capacity(weights, days):
    """变体：答案二分（在答案空间上二分）。

    思路：能力越大所需天数越少，具有单调性；二分出第一个让所需天数不超过 days 的能力。
    """
    def days_needed(capacity):
        used = 1
        load = 0
        for w in weights:
            if load + w > capacity:
                used += 1
                load = 0
            load += w
        return used

    left, right = max(weights), sum(weights)
    while left < right:
        mid = (left + right) // 2
        if days_needed(mid) <= days:
            right = mid
        else:
            left = mid + 1
    return left
