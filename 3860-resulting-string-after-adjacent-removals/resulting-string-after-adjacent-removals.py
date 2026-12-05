from collections import deque

class Solution:
    def resultingString(self, s: str) -> str:
        dq = deque([])

        for i in range(len(s)):
            if len(dq) == 0:
                dq.append(s[i])
            elif abs(ord(s[i]) - ord(dq[-1])) == 1 or abs(ord(s[i]) - ord(dq[-1])) == 25:
                dq.pop()
            else:
                dq.append(s[i])

        return "".join(dq)
