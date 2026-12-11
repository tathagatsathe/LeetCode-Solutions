class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i = p1 = -1

        if len(s) > len(t):
            return False

        for j in range(len(t)):
            if p1+1 < len(s):
                if s[p1+1] == t[j]:
                    p1+=1
                else:
                    p1 = max(i+1, p1)
            if i+1 < len(s) and s[i+1] == t[j]:
                i+=1

        return i == len(s) - 1 or p1 == len(s) - 1