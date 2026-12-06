class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for t in s.split():
            w, k = t.split('#')
            d = int(k) % 26
            res.append(''.join(chr((ord(c) - 97 - d) % 26 + 97) for c in w))
        return ' '.join(res)