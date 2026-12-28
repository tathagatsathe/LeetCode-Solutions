class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        l = [0]*n

        farthest_idx = -1
        for i in range(n):
            if lights[i]:
                farthest_idx = max(lights[i] + i, farthest_idx)
            if i <= farthest_idx:
                l[i] = 1


        farthest_idx = n
        for i in range(n-1, -1, -1):
            if lights[i]:
                farthest_idx = min(i - lights[i], farthest_idx)
            if i >= farthest_idx:
                l[i] = 1

        ans = 0
        count_of_continuos_no_bulb = 0
        for i in range(n):
            if l[i]:
                ans+=math.ceil(count_of_continuos_no_bulb/3)
                count_of_continuos_no_bulb = 0
            else:
                count_of_continuos_no_bulb+=1

        ans+=math.ceil(count_of_continuos_no_bulb/3)

        return ans
