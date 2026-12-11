class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        exact = fixed = 0

        for c in t:
            nxt = fixed
            if fixed < n and c == s[fixed]:
                nxt = fixed + 1
            nxt = max(nxt, exact + 1)

            if exact < n and c == s[exact]:
                exact += 1
            fixed = nxt

        return fixed >= n