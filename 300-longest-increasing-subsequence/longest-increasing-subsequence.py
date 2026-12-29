class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n= len(nums)
        d = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[i]> nums[j] and d[i] < d[j] + 1:
                    d[i] = d[j] +1
        return max(d)