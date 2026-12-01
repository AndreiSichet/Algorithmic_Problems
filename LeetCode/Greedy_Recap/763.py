class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        ans = []
        positions = {}
        for i, char in enumerate(s):
            if char not in positions:
                positions[char] = [i, i]
            else:
                positions[char][1] = i
        first = 0
        last = positions[s[0]][1]
        for i, c in enumerate(s):
            last = max(last, positions[c][1])
            if i == last:
                ans.append(last - first + 1)
                first = i + 1
        return ans