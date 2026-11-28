class Solution:
    def maxPower(self, stations: list[int], r: int, k: int) -> int:
        n = len(stations)
        curr_power = sum(stations[:r+1])
        power = [curr_power]

        for i in range(1, n):
            if i - r - 1 >= 0:
                curr_power-=stations[i-r-1]
            if i + r < n:
                curr_power+=stations[i+r]
            power.append(curr_power)

        low, high = min(power), max(power) + k
        ans = low


        while low <= high:
            mid = (low + high)//2
            remaining = k
            running_add = 0
            diff = [0]*n
            for i in range(n):
                running_add+=diff[i]
                if power[i] + running_add < mid:
                    stations_to_add = mid - power[i] - running_add
                    remaining-=stations_to_add
                    if remaining < 0:
                        break
                    if i + 2*r + 1 < n:
                        diff[i + 2*r + 1]-=stations_to_add
                    running_add+=stations_to_add

            if remaining < 0:
                high = mid - 1
            else:
                low = mid + 1
                ans = mid

        return ans

