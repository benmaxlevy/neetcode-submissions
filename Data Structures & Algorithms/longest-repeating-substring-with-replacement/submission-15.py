class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # replace non-most-frequent chars with most frequent char
        frequencyMap = defaultdict(int)
        result = 0
        left = 0
        
        for right in range(len(s)):
            frequencyMap[s[right]] += 1
            
            while (right - left + 1) - max(frequencyMap.values()) > k:
                frequencyMap[s[left]] -= 1
                left += 1
            
            result = max(result, right - left + 1)

        return result
