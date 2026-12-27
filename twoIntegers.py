"""
Example 1:

Input: a = 1, b = 2
Output: 3
Example 2:

Input: a = 2, b = 3
Output: 5

"""
def getSum(a, b):

    MASK = 0xFFFFFFFF   # 32 个 1, 把数字锁在 32 位里
    MAX = 0x7FFFFFFF    # 32 位有符号整数的最大值

    while b != 0:
        carry = ((a & b) << 1) & MASK   # 进位
        a = (a ^ b) & MASK              # 不进位的和
        b = carry                       # 下一轮把进位加回去

    return a if a <= MAX else ~(a ^ MASK)  # 超过 MAX 说明是负数, 转回来


print(getSum(1, 2))      # 3
print(getSum(-1, 1))     # 0
print(getSum(-2, -3))   # -5


