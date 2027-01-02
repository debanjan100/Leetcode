class Solution:
    def secondHighest(self, s: str) -> int:
        unique_digit = {int(char) for char in s if char.isdigit()}
        top_2 = heapq.nlargest(2,unique_digit) 
        return top_2[1] if len(top_2) ==2 else -1
        