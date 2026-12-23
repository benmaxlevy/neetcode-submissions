class Solution:
    def decodeString(self, s: str) -> str:
        result = ''
        currIter = ''

        stack = []

        for char in s:
            if char.isnumeric():
                currIter += char
            elif char == '[':
                stack.append((int(currIter), ''))
                currIter = ''
            elif char == ']':
                times, string = stack.pop()
                currStr = string * times

                if len(stack) > 0:                  
                    stack[-1] = (stack[-1][0], stack[-1][1] + currStr)
                else:
                    result += currStr
            else:
                if len(stack) > 0:
                    stack[-1] = (stack[-1][0], stack[-1][1] + char)
                else:
                    result += char

        return result
