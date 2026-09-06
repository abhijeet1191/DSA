class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            sign = -1
            x = -x
        else:
            sign = 1   
        rev_num=0
        while x > 0:
            last_digit= x % 10
            rev_num = (rev_num * 10) + last_digit
            x = x // 10
        rev_num = rev_num * sign
        if rev_num < -(2**31) or rev_num > (2**31 - 1):
            return 0
        return rev_num