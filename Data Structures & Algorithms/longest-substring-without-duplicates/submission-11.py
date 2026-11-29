class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        charFreq = defaultdict(int)
        maxLen = 0
        left = 0

        for right in range(len(s)):
            charFreq[s[right]] += 1

            while charFreq[s[right]] > 1:
                charFreq[s[left]] -= 1
                left += 1

            maxLen = max(maxLen, right - left + 1)

        return maxLen
            