class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 0:
            return 0

        freq = [0] * 26
        left = 0

        maxLen = 0

        for right, char in enumerate(s):
            freq[ord(char) - ord('A')] += 1
            currK = right - left + 1 - max(freq)

            while currK > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
                currK = right - left + 1 - max(freq)
            
            maxLen = max(maxLen, right - left + 1)
        
        return maxLen