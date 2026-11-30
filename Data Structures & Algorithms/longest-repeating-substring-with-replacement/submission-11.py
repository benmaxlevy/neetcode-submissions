class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 0:
            return 0

        freq = [0] * 26
        left = 0

        maxLen = 0
        maxFreq = 0

        for right, char in enumerate(s):
            freq[ord(char) - ord('A')] += 1
            maxFreq = max(maxFreq, freq[ord(char) - ord('A')])

            currK = right - left + 1 - maxFreq

            while currK > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
                currK = right - left + 1 - maxFreq
            
            maxLen = max(maxLen, right - left + 1)
        
        return maxLen