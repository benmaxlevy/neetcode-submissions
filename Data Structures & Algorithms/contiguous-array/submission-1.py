class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        numZeros = []
        numOnes = []

        priorOne = 0
        priorZero = 0
        for num in nums:
            if num == 1:
                numOnes.append(1 + priorOne)
                priorOne += 1
                numZeros.append(priorZero)
            else:
                numZeros.append(1 + priorZero)
                priorZero += 1
                numOnes.append(priorOne)

        delta = { 0: -1 }

        maxLen = 0

        for i in range(len(numOnes)):
            diff = numZeros[i] - numOnes[i]

            if diff in delta:
                maxLen = max(maxLen, i - delta[diff])

            if diff not in delta:
                delta[diff] = i



        return maxLen
