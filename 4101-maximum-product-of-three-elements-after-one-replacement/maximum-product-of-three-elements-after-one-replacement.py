class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = b = 0  # the largest and the second largest |x|
        for x in map(abs, nums):
            if x > a:
                a, b = x, a
            elif x > b:
                b = x
        return a * b * 10**5