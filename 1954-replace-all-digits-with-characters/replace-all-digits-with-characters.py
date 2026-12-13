class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ""
        val = 0
        for i in s:
            if i.isalpha():
                l += i
                val = ord(i)
            else:
                l += str(chr(val+int(i)))
        return l