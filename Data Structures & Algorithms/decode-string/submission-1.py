class Solution:
    def decodeString(self, s: str) -> str:
        currCount = ""
        result = ""
        stack = []

        for c in s:
            print(c, currCount)
            if c.isdigit():
                currCount += c
            elif c == '[':
                stack.append((int(currCount), ""))
                currCount = ""
            elif c == ']':
                times, string = stack.pop()
                
                substr = ""
                for _ in range(times):
                    substr += string

                if len(stack) == 0:
                    result += substr
                else:
                    stack[-1] = (stack[-1][0], stack[-1][1] + substr)
            else:
                if len(stack) == 0:
                    result += c
                else:
                    stack[-1] = (stack[-1][0], stack[-1][1] + c)

        return result