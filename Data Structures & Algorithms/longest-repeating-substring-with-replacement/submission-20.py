class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLen = 0
        left = 0
        freq = [0] * 26

        for right in range(len(s)):
            freq[ord(s[right]) - ord('A')] += 1

            currK = right - left + 1 - max(freq)

            while currK > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
                currK = right - left + 1 - max(freq)


            maxLen = max(maxLen, right - left + 1)
                
        return maxLen
            