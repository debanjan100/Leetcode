class Solution:
    def findCenter(self, A: List[List[int]]) -> int:
        return A[0][A[0][1] in A[1]]