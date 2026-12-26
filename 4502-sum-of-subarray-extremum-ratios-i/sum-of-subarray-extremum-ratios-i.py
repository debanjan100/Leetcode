class Solution:
  def extremumRatioSum(self, a: list[int]) -> float:
    r = 0.0
    for i in range(len(a)):
      x = y = a[i]
      for v in a[i:]:
        if v > x:
          x = v
        elif v < y:
          y = v
        r += x / y
    return r