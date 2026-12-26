class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        ans = []

        for i in range(1, 101):
            if bulbs.count(i) % 2 != 0:
                ans.append(i)

        return ans