import numpy as np

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        d = np.diff(nums, prepend=nan, append=nan)  # sentinels
        j = np.arange(len(d))

        def runs(d):  # the run of equal differences that ends at j
            return j - np.maximum.accumulate(j * (d != np.roll(d, 1))) + 1

        left, right = runs(d), runs(d[::-1])[::-1]
        s = d[1:-2] + d[2:-1]  # j replaced: both difs become s / 2
        l = left[:-3] * (2 * d[:-3] == s)
        r = right[3:] * (2 * d[3:] == s)

        return int(min(max(left.max() + 1, (l + 2 + r).max()), len(nums) - 1)) + 1