class Solution:
    def decodeString(self, s: str) -> str:
        rep = ''
        stack = []
        result = ''

        currStr = ''

        for char in s: 
            if char.isnumeric():
                rep += char
            elif char == '[':
                stack.append((currStr, int(rep)))
                currStr = ''
                rep = ''
            elif char == ']':
                currStr = ''
                rep = ''
                toAdd = stack.pop()

                for _ in range(toAdd[1]):
                    if len(stack) > 0:
                        stack[-1] = (stack[-1][0] + toAdd[0], stack[-1][1])
                    else:
                        result += toAdd[0]
            else:
                if len(stack) > 0:
                    stack[-1] = (stack[-1][0] + char, stack[-1][1])
                else:
                    result += char

        return result
