class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        curr = 0

        for i in range(len(s)):
            ch = s[i]

            curr += i - last.get(ch, -1)
            ans += curr

            last[ch] = i

        return ans