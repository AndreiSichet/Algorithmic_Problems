class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        wordDict=set(wordDict)
        dp=[False]*(len(s)+1)
        dp[0]=True
        for i in range(len(s)+1):
            for j in range(i+1):
                if dp[j] and s[j:i] in wordDict:
                    dp[i]=True
                    break
        return dp[len(s)]