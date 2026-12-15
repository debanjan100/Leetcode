class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n = len(nums)
        ds = [0] * n
        for i, x in enumerate(nums):
            s = 0
            while x:
                s += x % 10
                x //= 10
            ds[i] = s

        cnt = [0] * 82
        ans = 0
        for j in range(d, n):
            cnt[ds[j - d]] += 1
            ans += cnt[ds[j]]
        return ans
