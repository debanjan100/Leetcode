class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, bc, ac, abc = lcm(a, b), lcm(b, c), lcm(a, c), lcm(lcm(a, b), c)

        def freq(x):
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc

        lo = max((n - 3) * abc // freq(abc), 0) + 1
        hi = min(n * min(a, b, c), 2 * 10**9) + 1

        return bisect_left(range(lo, hi), n, key=freq) + lo