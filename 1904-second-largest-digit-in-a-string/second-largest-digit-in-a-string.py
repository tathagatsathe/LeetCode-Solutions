class Solution:
    def secondHighest(self, s: str) -> int:
        largest = secondLargest = -1

        for i in s:
            if not ord('a') <= ord(i) <= ord('z'):
                if int(i) > largest:
                    secondLargest = largest
                    largest = int(i)
                elif int(i) != largest and int(i) > secondLargest:
                    secondLargest = int(i)

        return secondLargest