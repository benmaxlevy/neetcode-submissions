class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freqS1 = [0] * 26

        for char in s1:
            freqS1[ord(char) - ord('a')] += 1
        
        currFreq = [0] * 26

        left = 0
        for right in range(len(s2)):
            rIdx = ord(s2[right]) - ord('a')
            currFreq[rIdx] += 1

            lIdx = ord(s2[left]) - ord('a')

            while left < len(s2) - 1 and freqS1[lIdx] < currFreq[lIdx]:
                currFreq[lIdx] -= 1
                left += 1
                lIdx = ord(s2[left]) - ord('a')
            
            if freqS1 == currFreq:
                return True

        return False