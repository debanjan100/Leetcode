class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)