from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        for c in counts:
            if counts[c] == 1:
                k-=1
            if k == 0:
                return c

        return ""