class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)

        length_of_2Dmatrix = max(ord('Z'), ord('z'), ord('9')) + 1
        mappingMatrix = [[False]*length_of_2Dmatrix for _ in range(length_of_2Dmatrix)]

        for old, new in mappings:
            mappingMatrix[ord(old)][ord(new)] = True

        substrings = []

        for i in range(n - m + 1):
            diff = 0
            addToSubstring = True
            for j in range(m):
                if s[i + j] != sub[j]:
                    if mappingMatrix[ord(sub[j])][ord(s[i + j])] == False:
                        addToSubstring = False
                        break
                    diff+=1
            if addToSubstring:
                substrings.append([diff, i])

        substrings.sort()

        for diff, sub_idx in substrings:
            for i in range(m):
                if sub[i] != s[sub_idx+i]:
                    if mappingMatrix[ord(sub[i])][ord(s[sub_idx+i])] == False:
                        break
                    diff-=1
                if diff == 0:
                    return True
        
        return False
        


        